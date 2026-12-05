---
title: "分享发送与接收实践"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/sharingandreceivingpractices-0000002776952510
fileName: sharingandreceivingpractices-0000002776952510
lang: cn
section: "行业解决方案 > 行业分类 > 金融理财类行业解决方案 > 关键场景示例"
updated: "2026-11-25 03:48:45"
---
# 分享发送与接收实践

#### 场景介绍

H5活动页、资讯页与ArkTS详情页阅读后，需把链接、正文、长图或附件分享到第三方应用，并在接收侧继续处理。

本示例基于Share Kit的[systemShare](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/share-introduction)实现H5与ArkTS两种分享入口，经ArkWeb的[javaScriptProxy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-web)把分享能力注入H5页面，用Navigation统一跳转；接收侧经getSharedData读取内容，用表格解析与Core Vision Kit的[通用文字识别](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/core-vision-text-recognition-api)提取表格与发票字段。

本示例适用于下述场景：

1. H5页面发起分享：经注入的桥接对象把链接、正文或整页截图交给系统分享面板并回传结果。
2. ArkTS详情页分享：底部按钮一键拉起系统分享面板，把链接交给第三方应用。
3. 接收第三方分享内容：接收文本、链接、图片、PDF或.xlsx，进入对话页处理，链接可直接网页预览。
4. 接收表格并结构化展示：解析分享的.xlsx工作簿，或对分享图片做文字识别后还原为表格。
5. 接收图片并识别发票：对发票图片做文字识别与字段提取，填充票号、日期、购销方与金额，并给出字段完整度与金额勾稽提示。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/LRSLaqGVTaOYDqvOrKOngA/zh-cn_image_0000002792682702.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECDE8981F5D308F2FD794E2346E227B7274F286A193437406F36461679DD983B)

#### 实现思路

1. H5通过注入的桥接对象发起分享：H5页面不直接调用系统分享，而是经javaScriptProxy注入的NativeShare对象把请求交给H5ShareBridge。文章场景只暂存参数并通知页面弹面板，其余场景直接转发；结果经runJavaScript回传window.H5ShareBridge.onNative，页面未就绪先入队，pageReady后统一回放；bridge.js用requestId维护待回执表并设超时兜底。
  1. 只对文章场景暂存请求并通知页面，其余场景直接转发：
    ```
    // Only the article uses the custom half-integration chooser.
    try {
      const request = JSON.parse(raw) as Record<string, string>;
      if (request.scene !== 'S01') {
        this.service.request(raw);
        return;
      }
      if (this.sheetRequest) {
        this.deliver({
          event: 'share.result',
          requestId: request.requestId,
          status: 'FAIL',
          code: 'BUSY',
          message: this.stringRes($r('app.string.busy_share'))
        });
        return;
      }
      this.sheetRequest = raw;
      this.sheetRequestId = request.requestId;
      this.sheetTitle = typeof request.title === 'string' ? request.title : '';
      this.sheetDescription = typeof request.description === 'string' ? request.description : '';
      this.sheetContent = typeof request.content === 'string' ? request.content : '';
      this.context.eventHub.emit('openArticleShare');
    } catch (_) {
      this.service.request(raw);
    }
    ```
  2. 注入桥接对象，并只放开必要的三个方法：
    ```
    // H5 owns scene navigation to avoid duplicate titles.
    Web({
      src: $rawfile('h5/index.html'),
      controller: this.controller
    })
      .javaScriptAccess(true)
      .domStorageAccess(true)
      .fileAccess(false)
      .javaScriptProxy({
        object: this.bridge,
        name: 'NativeShare',
        methodList: ['request', 'goBack', 'showToast', 'getI18n'],
        controller: this.controller
      })
      .onPageEnd(() => this.bridge.pageReady())
      .onErrorReceive(() => this.error())
      .onLoadIntercept((event) => {
        if (!event) {
          return true;
        }
        const url = event.data.getRequestUrl();
        return !(url.startsWith('resource://rawfile/h5/') || url.startsWith('resource://RAWFILE/h5/'));
      })
    ```
2. 半模态分享面板与整页截图：面板提供自定义分享、文字、截图与链接四个入口，chooseShare按类型分派：链接沿用原始请求，文字改为文本类型，截图则先截屏再按图片分享。整页截图先用runJavaScript读取网页滚动尺寸，再按尺寸调用webPageSnapshot截取整页，结果经ImagePacker编码为JPEG写入沙箱，以fileId为snapshot的图片请求交给分享服务；开启整页绘制由enableWholeWebPageDrawing在Web组件初始化前完成。
  1. 面板关闭后按选择结果分派，未选择视为取消：
    ```
    const id = this.sheetRequestId;
    const raw = this.sheetRequest;
    this.sheetRequest = '';
    this.sheetRequestId = '';
    if (!id) {
      return;
    }
    if (kind === 'text') {
      this.shareArticleText(id);
      return;
    }
    if (kind === 'snapshot') {
      this.shareSnapshot(id);
      return;
    }
    if (raw) {
      this.service.request(raw);
    }
    ```
  2. 先读取滚动尺寸，再按尺寸整页截图：
    ```
    const path = this.context.filesDir + '/snapshot.jpg';
    this.controller.runJavaScript(
      'JSON.stringify([document.documentElement.scrollWidth, document.documentElement.scrollHeight])')
      .then((value: string) => {
        const info: webview.SnapshotInfo = {
          id: 'snapshot'
        };
        try {
          const size = JSON.parse(value) as number[];
          if (typeof size[0] === 'number' && typeof size[1] === 'number' && size[0] > 0 && size[1] > 0) {
            const width = Math.min(Math.round(size[0]), 16000);
            const height = Math.min(Math.round(size[1]), 16000);
            info.size = {
              width: `${width}px`,
              height: `${height}px`
            };
          }
        } catch (_) {
        }
        this.controller.webPageSnapshot(info, (error: BusinessError, result: webview.SnapshotResult) => {
          if (error || !result || !result.imagePixelMap) {
            hilog.error(0x0000, TAG,
              `snapshot failed code=${error ? error.code : -1} status=${result ? result.status : false}`);
            this.snapshotFailed(id);
            return;
          }
          this.saveSnapshot(id, result.imagePixelMap, path);
        });
      })
      .catch((error: BusinessError) => {
        hilog.error(0x0000, TAG, `snapshot render failed code=${error ? error.code : -1}`);
        this.snapshotFailed(id);
      });
    ```
3. ArkTS全接模式分享与结果确认：ArkTS详情页经底部按钮发起全接模式分享，ShareRequest约定场景、类型、标题与本地文件标识后统一交给NativeShareService。服务先做参数校验与互斥判断，再按类型构造SharedData（文本、链接、图片、文件），经ShareController.show拉起系统面板并注册关闭与完成回调；面板关闭不等于发送成功，dismiss与shareCompleted统一记为未确认状态，设90秒超时兜底。
  1. 先校验再构造数据，按类型分发到不同SharedData：
    ```
    let r: ShareRequest;
    try {
      if (typeof raw !== 'string' || raw.length > 24000) {
        throw new Error('INVALID_REQUEST');
      }
      r = JSON.parse(raw) as ShareRequest;
    } catch (_) {
      this.result('', 'FAIL', 'INVALID_REQUEST',
        this.context.resourceManager.getStringSync($r('app.string.invalid_request_msg').id));
      return;
    }
    const id = r && typeof r.requestId === 'string' ? r.requestId.slice(0, 80) : '';
    if (this.active) {
      this.result(id, 'FAIL', 'BUSY', this.context.resourceManager.getStringSync($r('app.string.busy_msg').id));
      return;
    }
    try {
      this.validate(r);
    } catch (e) {
      const code = (e as Error)
        .message;
      this.result(id, 'FAIL', code, code === 'FILE_UNAVAILABLE' ?
        this.context.resourceManager.getStringSync($r('app.string.share_file_failed_msg').id) :
        this.context.resourceManager.getStringSync($r('app.string.share_content_invalid_msg').id));
      return;
    }
    this.active = id;
    this.timer = setTimeout(() => this.finish('UNKNOWN', 'TIMEOUT',
      this.context.resourceManager.getStringSync($r('app.string.timeout_msg').id)), 90000);
    try {
      let data: systemShare.SharedData;
      if (r.type === 'text') {
        data = this.shareText(r);
      } else if (r.type === 'link') {
        data = await this.shareLink(r);
      } else if (r.type === 'image') {
        data = await this.shareImage(r);
      } else {
        data = await this.shareFile(r);
      }
      if (this.active !== id) {
        return;
      }
      if (r.scene === 'S04') {
        await new TaskStore(this.context)
          .begin(id);
      }
      const controller = new systemShare.ShareController(data);
      this.controller = controller;
      // Dismiss alone does not prove cancel or final delivery. Preserve UNKNOWN.
      this.dismissCallback = () => {
        this.dismissTimer =
          setTimeout(() => this.finish('UNKNOWN', 'PANEL_DISMISSED',
            this.context.resourceManager.getStringSync($r('app.string.panel_dismissed_msg').id)), 500);
      };
      controller.on('dismiss', this.dismissCallback);
      controller.on('shareCompleted', () => {
        this.finish('UNKNOWN', 'OPERATION_COMPLETED',
          this.context.resourceManager.getStringSync($r('app.string.operation_completed_msg').id));
      });
      await controller.show(this.context, {
        selectionMode: systemShare.SelectionMode.SINGLE,
        previewMode: systemShare.SharePreviewMode.DEFAULT
      });
      if (this.active === id) {
        this.notifyH5({
          event: 'share.progress',
          requestId: id,
          status: 'UNKNOWN',
          code: 'PANEL_SHOWN',
          message: this.context.resourceManager.getStringSync($r('app.string.share_panel_shown_msg').id)
        });
      }
    } catch (e) {
      const error = e as BusinessError;
      console.error(`[NativeShareService] systemShare.show failed code=${String(error.code)} ` +
        `msg=${String(error.message)}`);
      this.finish('FAIL', String(error.code || 'SHARE_FAILED'),
        this.context.resourceManager.getStringSync($r('app.string.share_failed_msg').id));
    }
    ```
  2. 结果统一收敛，关闭与完成都记为未确认：
    ```
    const id = this.active;
    if (!id) {
      return;
    }
    this.active = '';
    clearTimeout(this.timer);
    clearTimeout(this.dismissTimer);
    try {
      this.controller?.off('dismiss', this.dismissCallback);
      this.controller?.off('shareCompleted');
    } catch (_) {
    }
    this.controller = undefined;
    this.result(id, status, code, message);
    ```
4. 接收内容分发与安全校验：EntryAbility在onCreate/onNewWant收到ohos.want.action.sendData后调用receiveShare，对记录数量、类型白名单、文本长度、业务标识、URI协议与文件大小（不超过20MB）逐项校验，图片额外校验尺寸上限，并把授权范围内的文件复制到沙箱组装为统一接收数据。Index经LocalStorage与@Watch订阅启动参数，对单次更新丢失做有限次轮询补偿，再跳转ReceivePage。
  1. 接收任务带代次与超时，过期结果直接丢弃：
    ```
    const generation = ++this.generation;
    if (want.action !== 'ohos.want.action.sendData') {
      const state: LaunchState = {
        kind: 'home',
        uri: '',
        received: emptyReceived()
      };
      this.storage.setOrCreate('launch', JSON.stringify(state));
      return;
    }
    const sequence = Date.now() + generation;
    // Never publish an intermediate loading state: the receive page must mount with the
    // final payload so a missed follow-up update cannot leave it stuck on the mask.
    const timer = setTimeout(() => {
      if (generation !== this.generation) {
        return;
      }
      this.generation++;
      const failed: LaunchState = {
        sequence: sequence,
        kind: 'receive',
        uri: '',
        received: emptyReceived()
      };
      failed.received.error = this.context.resourceManager.getStringSync($r('app.string.read_timeout').id);
      this.storage.setOrCreate('launch', JSON.stringify(failed));
    }, 15000);
    const received = await NativeShareService.receiveShare(want, this.context);
    clearTimeout(timer);
    if (generation !== this.generation) {
      return;
    }
    const state: LaunchState = {
      sequence: sequence,
      kind: 'receive',
      uri: '',
      received: received
    };
    this.storage.setOrCreate('launch', JSON.stringify(state));
    ```
  2. 校验类型与大小后，把授权文件复制到沙箱再离开分享会话：
    ```
    const received = emptyReceived();
    try {
      const data = await systemShare.getSharedData(want);
      const records = data.getRecords();
      if (records.length !== 1) {
        throw new Error(context.resourceManager.getStringSync($r('app.string.choose_one_msg').id));
      }
      const record = records[0];
      const isImage = utd.getTypeDescriptor(record.utd)
        .belongsTo(utd.UniformDataType.IMAGE);
      const isText = utd.getTypeDescriptor(record.utd)
        .belongsTo(utd.UniformDataType.TEXT);
      if (!isImage && !isText && record.utd !== utd.UniformDataType.HYPERLINK &&
        record.utd !== utd.UniformDataType.PDF && record.utd !== 'org.openxmlformats.spreadsheetml.sheet') {
        throw new Error(context.resourceManager.getStringSync($r('app.string.share_unsupported_type').id));
      }
      if (record.content && (typeof record.content !== 'string' || record.content.length > 16000)) {
        throw new Error(context.resourceManager.getStringSync($r('app.string.share_content_too_long').id));
      }
      received.content = record.content || '';
      received.description = typeof record.description === 'string' ? record.description.slice(0, 1000) : '';
      received.title = (record.title ||
        context.resourceManager.getStringSync($r('app.string.received_default_title').id))
        .slice(0, 160);
      received.utd = record.utd;
      received.uri = record.uri || '';
      const requestId = record.extraData?.requestId;
      received.requestId = typeof requestId === 'string' ? requestId : '';
      const businessType = record.extraData?.businessType;
      const businessId = record.extraData?.businessId;
      if ((businessType !== undefined && (typeof businessType !== 'string' || businessType.length > 80)) ||
        (businessId !== undefined && (typeof businessId !== 'string' || businessId.length > 80))) {
        throw new Error(context.resourceManager.getStringSync($r('app.string.share_business_id_invalid').id));
      }
      received.businessType = typeof businessType === 'string' ? businessType : '';
      received.businessId = typeof businessId === 'string' ? businessId : '';
      if (isImage && !received.uri) {
        throw new Error(context.resourceManager.getStringSync($r('app.string.missing_image_msg').id));
      }
      if (received.uri) {
        if (!/^file:\/\//.test(received.uri)) {
          throw new Error(context.resourceManager.getStringSync($r('app.string.unsupported_uri_msg').id));
        }
        const file = fs.openSync(received.uri, fs.OpenMode.READ_ONLY);
        try {
          const size = fs.statSync(file.fd)
            .size;
          if (size <= 0 || size > 20 * 1024 * 1024) {
            throw new Error(context.resourceManager.getStringSync($r('app.string.file_too_large_msg').id));
          }
          // Preserve the granted content before leaving the sending application's share session.
          const suffix = record.utd === 'org.openxmlformats.spreadsheetml.sheet' ? '.xlsx' :
            record.utd === utd.UniformDataType.PDF ? '.pdf' : isImage ? '.img' : '.txt';
          const savedPath = context.filesDir + '/received-' + Date.now() + suffix;
          fs.copyFileSync(file.fd, savedPath);
          received.uri = fileUri.getUriFromPath(savedPath);
          if (isImage) {
            const source = image.createImageSource(savedPath);
            try {
              const info = await source.getImageInfo();
              if (info.size.width <= 0 || info.size.height <= 0 || info.size.width * info.size.height > 60000000) {
                throw new Error(
                  context.resourceManager.getStringSync($r('app.string.share_image_size_unsupported').id));
              }
            } finally {
              await source.release();
            }
            received.image = received.uri;
          }
        } finally {
          fs.closeSync(file);
        }
      } else if (!received.content) {
        throw new Error(context.resourceManager.getStringSync($r('app.string.share_content_empty').id));
      }
    } catch (_) {
      received.error = context.resourceManager.getStringSync($r('app.string.receive_failed_msg').id);
    }
    return received;
    ```
5. 接收表格处理：表格来源有二：随分享收到的.xlsx文件，或接收图片后主动识别的表格。.xlsx先校验压缩包结构，再解压读取工作表与共享字符串；图片表格先做文字识别，再按文字框的纵坐标聚类成行、按横坐标间距切分成单元格。
  1. 压缩包校验覆盖目录项数量、符号链接、加密标记、路径穿越与展开体积，防止不可信工作簿进入解压接口：
    ```
    export function validateWorkbookZip(buffer: ArrayBuffer, context: common.UIAbilityContext): void {
      const view = new DataView(buffer);
      const bytes = new Uint8Array(buffer);
      let end = -1;
      for (let i = bytes.length - 22; i >= Math.max(0, bytes.length - 65557); i--) {
        if (view.getUint32(i, true) === 0x06054b50) {
          end = i;
          break;
        }
      }
      if (end < 0 || view.getUint16(end + 4, true) !== 0 || view.getUint16(end + 6, true) !== 0) {
        throw new Error(context.resourceManager.getStringSync($r('app.string.table_invalid_workbook').id));
      }
      const count = view.getUint16(end + 10, true);
      let offset = view.getUint32(end + 16, true);
      let total = 0;
      if (count > 200 || count < 1) {
        throw new Error(context.resourceManager.getStringSync($r('app.string.table_workbook_complex').id));
      }
      for (let i = 0; i < count; i++) {
        if (offset + 46 > end || view.getUint32(offset, true) !== 0x02014b50) {
          throw new Error(context.resourceManager.getStringSync($r('app.string.table_catalog_broken').id));
        }
        if (((view.getUint32(offset + 38, true) >>> 16) & 0xf000) === 0xa000) {
          throw new Error(context.resourceManager.getStringSync($r('app.string.table_symlink_unsupported').id));
        }
        const length = view.getUint16(offset + 28, true);
        const local = view.getUint32(offset + 42, true);
        if (offset + 46 + length > end || local + 30 > offset || view.getUint32(local, true) !== 0x04034b50 ||
          (view.getUint16(offset + 8, true) & 1) !== 0) {
          throw new Error(context.resourceManager.getStringSync($r('app.string.table_encrypted_unsupported').id));
        }
        const name = util.TextDecoder.create('utf-8')
          .decodeToString(bytes.slice(offset + 46, offset + 46 + length));
        if (!name || name.startsWith('/') || name.includes('\\') || name.includes(':') || name.includes('\u0000') ||
          name.split('/')
            .includes('..')) {
          throw new Error(context.resourceManager.getStringSync($r('app.string.table_path_invalid').id));
        }
        const localLength = view.getUint16(local + 26, true);
        const localName = util.TextDecoder.create('utf-8')
          .decodeToString(bytes.slice(local + 30, local + 30 + localLength));
        if (localName !== name) {
          throw new Error(context.resourceManager.getStringSync($r('app.string.table_catalog_mismatch').id));
        }
        total += view.getUint32(offset + 24, true);
        if (total > 10 * 1024 * 1024) {
          throw new Error(context.resourceManager.getStringSync($r('app.string.table_expanded_too_large').id));
        }
        offset += 46 + length + view.getUint16(offset + 30, true) + view.getUint16(offset + 32, true);
      }
    }
    ```
6. 接收发票识别处理：先做文字识别（OcrService统一封装：初始化识别服务、按需放大图片、收集带坐标的文本行、结束后释放资源），再交FinancialDocumentAnalyzer按关键词打分判定发票并提取字段；识别不到有效字段时给出提示，成功则切换发票视图。发票匹配关键字为中文领域词（OCR识别文本本身为中文，不随语言翻译），统一存放于rawfile/invoice_keywords.json由运行时加载，源码文件零中文。
  1. 关键词打分决定是否按发票处理：
    ```
    private static classify(text: string): DocumentClassification {
      const compact: string = text.toLowerCase()
        .replace(/\s+/g, '');
      let invoiceScore: number = 0;
      const invoiceEvidence: string[] = [];
    
      // Matching keywords come from the invoice_keywords.json rawfile (Chinese OCR domain terms).
      if (compact.includes(kw.title)) {
        invoiceScore += 4;
        invoiceEvidence.push('invoice title present');
      }
      if (compact.includes(kw.buyer) &&
        (compact.includes(kw.seller) || compact.includes(kw.alternateSeller))) {
        invoiceScore += 3;
        invoiceEvidence.push('buyer and seller sections present');
      }
      if (compact.includes(kw.tax) &&
        (compact.includes(kw.totalIncl) || compact.includes(kw.total))) {
        invoiceScore += 3;
        invoiceEvidence.push('tax and total-incl-tax present');
      }
      if (compact.includes(kw.invoiceNo) || compact.includes(kw.invoiceNoShort)) {
        invoiceScore += 2;
        invoiceEvidence.push('invoice number present');
      }
      if (FinancialDocumentAnalyzer.containsAny(compact, kw.invoiceFields)) {
        invoiceScore += 1;
        invoiceEvidence.push('invoice-specific fields present');
      }
    
      const kind: DocumentKind = invoiceScore >= 3 ? DocumentKind.INVOICE : DocumentKind.UNKNOWN;
      let confidence: string = 'pending';
      if (kind !== DocumentKind.UNKNOWN && invoiceScore >= 8) {
        confidence = 'high';
      } else if (kind !== DocumentKind.UNKNOWN) {
        confidence = 'medium';
      }
      return {
        kind: kind,
        invoiceScore: invoiceScore,
        confidence: confidence,
        evidence: invoiceEvidence,
      };
    }
    ```
  2. 认定为发票后，按标签就近提取票号、日期、购销方与金额，并计算字段完整度与金额勾稽：
    ```
    private static analyzeInvoice(lines: ParsingLine[],
      classification: DocumentClassification, context?: common.UIAbilityContext): FinancialAnalysis {
      const invoiceNumber: string = FinancialDocumentAnalyzer.findInvoiceNumber(lines);
      const invoiceDate: string = FinancialDocumentAnalyzer.findDateNear(lines, kw.dateLabels);
      const buyer: string = FinancialDocumentAnalyzer.findParty(lines, kw.buyer);
      const seller: string = FinancialDocumentAnalyzer.findParty(lines, kw.seller, kw.alternateSeller);
      const subtotal: number | undefined = FinancialDocumentAnalyzer.findAmountNear(lines, kw.subtotalLabels);
      const tax: number | undefined = FinancialDocumentAnalyzer.findAmountNear(lines, kw.taxLabels);
      const total: number | undefined = FinancialDocumentAnalyzer.findAmountNear(lines, kw.totalLabels);
      const unrecognized: string = str(context, $r('app.string.invoice_value_unrecognized'));
      const fields: AnalysisField[] = [
        {
          label: str(context, $r('app.string.invoice_field_type')),
          value: str(context, $r('app.string.invoice_value_invoice')),
          important: true
        },
        {
          label: str(context, $r('app.string.invoice_field_invoice_no')),
          value: invoiceNumber.length > 0 ? invoiceNumber : unrecognized,
          important: false
        },
        {
          label: str(context, $r('app.string.invoice_field_invoice_date')),
          value: invoiceDate.length > 0 ? invoiceDate : unrecognized,
          important: false
        },
        {
          label: str(context, $r('app.string.invoice_field_buyer')),
          value: buyer.length > 0 ? buyer : unrecognized,
          important: false
        },
        {
          label: str(context, $r('app.string.invoice_field_seller')),
          value: seller.length > 0 ? seller : unrecognized,
          important: false
        },
        {
          label: str(context, $r('app.string.invoice_field_subtotal')),
          value: subtotal !== undefined ? FinancialDocumentAnalyzer.formatMoney(subtotal) : unrecognized,
          important: false,
        },
        {
          label: str(context, $r('app.string.invoice_field_tax')),
          value: tax !== undefined ? FinancialDocumentAnalyzer.formatMoney(tax) : unrecognized,
          important: false,
        },
        {
          label: str(context, $r('app.string.invoice_field_total')),
          value: total !== undefined ? FinancialDocumentAnalyzer.formatMoney(total) : unrecognized,
          important: true,
        },
      ];
      let recognizedCount: number = 0;
      for (let index: number = 1; index < fields.length; index++) {
        if (fields[index].value !== unrecognized) {
          recognizedCount++;
        }
      }
      const findings: AnalysisFinding[] = [{
        title: str(context, $r('app.string.invoice_completeness_title')),
        detail: strWithArgs(context, $r('app.string.invoice_completeness_detail').id,
          recognizedCount, fields.length - 1),
        warning: recognizedCount < 5,
      }];
      if (subtotal !== undefined && tax !== undefined && total !== undefined) {
        const difference: number = Math.abs(subtotal + tax - total);
        findings.push({
          title: difference <= 0.02 ? str(context, $r('app.string.invoice_reconcile_ok_title')) :
            str(context, $r('app.string.invoice_reconcile_bad_title')),
          detail: difference <= 0.02 ? str(context, $r('app.string.invoice_reconcile_ok_detail')) :
            strWithArgs(context, $r('app.string.invoice_reconcile_bad_detail').id,
              FinancialDocumentAnalyzer.formatMoney(difference)),
          warning: difference > 0.02,
        });
      }
      findings.push({
        title: str(context, $r('app.string.invoice_no_verify_title')),
        detail: str(context, $r('app.string.invoice_no_verify_detail')),
        warning: false,
      });
      return {
        classification: classification,
        fields: fields,
        findings: findings,
      };
    }
    ```

- 对话记录经preferences持久化，写入走串行队列避免并发覆盖，flush失败时把旧值写回；图片消息先复制到应用沙箱再落库，防止原授权失效后图片不可用。
- 本示例为演示工程，H5页面内容与图片均来自本地rawfile资源，不请求真实网络内容；通用文字识别依赖设备端AI能力，模拟器上可能无法使用，表格与发票识别建议在支持该能力的真机上验证。
- 分享结果只做"已发起/已返回"的状态回传：系统面板关闭或第三方发送成功都不代表业务成功，统一记为未确认（UNKNOWN），业务侧需自行确认真实结果；发票识别不连接税务平台、不判断发票真伪，分享任务与积分仅本地演示，生产环境必须由服务端确认。

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 权限说明

获取网络访问权限：[ohos.permission.INTERNET](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissioninternet)。

#### 工程目录

```
├──AppScope
│  └──app.json5                                       // 应用包名与版本信息
├──entry/src/main
│  ├──module.json5                                    // 模块配置、Ability与权限声明
│  ├──ets
│  │  ├──entryability
│  │  │  └──EntryAbility.ets                          // 应用入口，接收分享意图并写入启动参数
│  │  ├──entrybackupability
│  │  │  └──EntryBackupAbility.ets                    // 响应系统备份与恢复回调
│  │  ├──components
│  │  │  └──BackButton.ets                            // 通用圆形返回按钮
│  │  ├──pages
│  │  │  ├──Index.ets                                 // 首页与Navigation路由根
│  │  │  ├──H5Page.ets                                // H5文章页、注入桥与半模态分享面板
│  │  │  ├──NativeSharePage.ets                       // ArkTS详情页与分享入口
│  │  │  ├──ReceivePage.ets                           // 接收页：对话、表格与发票
│  │  │  └──LinkViewerPage.ets                        // 链接网页预览页
│  │  └──services
│  │     ├──H5ShareBridge.ets                         // H5与ArkTS分享桥接与结果回传
│  │     ├──NativeShareService.ets                    // Share Kit分享与接收核心
│  │     ├──Models.ets                                // 分享与接收数据模型
│  │     ├──ReceiveDispatch.ets                       // 接收类型判定、链接与表格校验
│  │     ├──ReceiveSession.ets                        // 接收会话暂存与消息组装
│  │     ├──ChatStore.ets                             // 对话记录持久化
│  │     ├──TableImport.ets                           // .xlsx解析与图片表格识别
│  │     ├──OcrService.ets                            // 通用文字识别服务
│  │     ├──FinancialDocumentAnalyzer.ets             // 发票判定与字段提取
│  │     └──TaskStore.ets                             // 分享任务与积分本地存储（演示）
│  └──resources
│     ├──base                                         // 默认（中文）资源
│     │  ├──element
│     │  │  ├──color.json                             // 默认启动窗口背景色
│     │  │  ├──float.json                             // 字号定义
│     │  │  ├──h5.json                                // 应用显示名称
│     │  │  └──string.json                            // 界面文案与示例链接
│     │  ├──media                                     // 应用图标与返回图标资源
│     │  └──profile                                   // main_pages与备份配置
│     ├──zh_CN/element/string.json                    // 中文界面文案
│     ├──en_US/element/string.json                    // 英文界面文案与英文示例链接
│     ├──dark/element
│     │  └──color.json                                // 深色模式启动窗口背景色
│     └──rawfile/h5                                   // H5文章页资源
│        ├──index.html                                // 文章页结构与data-i18n本地化标记
│        ├──style.css                                 // 文章页样式
│        ├──app.js                                    // 文章页交互、分享调用与字典注入
│        ├──bridge.js                                 // H5侧请求管理（requestId与超时回执）
│        ├──domain.js                                 // 分享链接路由白名单（独立示例模块）
│        └──share-mechanism.png / share.svg / …       // 文章与分享面板图片资源（机制图为英文版）
```

#### 模块依赖

本示例无三方依赖，所用能力均来自HarmonyOS系统Kit（Share Kit、ArkWeb、Core Vision Kit、ArkData等）。

#### 参考文档

- Share Kit简介
- Web组件与javaScriptProxy
- 通用文字识别
- 图片处理ImagePacker
- 首选项preferences

#### 示例代码

[分享发送与接收实践示例代码](https://gitcode.com/scenario_samples/SharingAndReceivingPractices)
