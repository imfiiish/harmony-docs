---
title: "试卷PDF导入与长图导出解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/pdf_to_long_image-0000002349147473
fileName: pdf_to_long_image-0000002349147473
lang: cn
section: "行业解决方案 > 行业分类 > 教育类行业解决方案 > 关键场景示例"
updated: "2026-11-17 07:08:24"
---
# 试卷PDF导入与长图导出解决方案

#### 场景介绍

本文适用于文档处理类应用的开发，针对教育、办公等场景下用户将PDF文档转换为长图片的常见需求，介绍了如何基于[PDF Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pdf-kit-guide)和[Image Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-kit)实现[PDF文档加载与预览](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pdf-arkts-pdfview-component#pdfview)、PDF转长图、长图编码与保存到图库等开发场景。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/jRCYVFFySRec-GcxOexp4A/zh-cn_image_0000002810793863.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=8193031DC96875782F3EB010E1C9033FADF5B2A4A031099339A62EF87F1B7C95)

#### 实现思路

本解决方案基于[PDF Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pdf-kit-guide)与ImageKit实现PDF文档列表展示、加载渲染、转长图与保存到相册的完整流程，整体实现步骤如下：

**场景一：PDF文档列表展示与选择：**

场景描述：

应用首页展示PDF文档列表，用户可点击列表项进入PDF查看页面。

实现原理：

文件列表通过List+ForEach渲染。用户点击列表项时，应用将所选文件的文件名与显示名称存入AppStorage，并通过NavPathStack跳转至PDF查看页面。

开发步骤：

1. 定义文件列表数据模型。
  ```
  export interface FileListItem {
    icon: Resource,
    fileName: string,
    displayName: Resource,
    filePath: string,
    info: string
  }
  
  export const FILE_DATA: FileListItem[] = [
    {
      icon: $r('app.media.pdf'),
      fileName: 'sample_1.pdf',
      displayName: $r('app.string.sample_file_1'),
      filePath: '',
      info: '2025/03/23 - 25 KB'
    },
    {
      icon: $r('app.media.pdf'),
      fileName: 'sample_2.pdf',
      displayName: $r('app.string.sample_file_2'),
      filePath: '',
      info: '2025/03/23 - 25 KB'
    },
    {
      icon: $r('app.media.pdf'),
      fileName: 'sample_3.pdf',
      displayName: $r('app.string.sample_file_3'),
      filePath: '',
      info: '2025/03/23 - 25 KB'
    }
  ];
  ```

1. 使用List和ForEach渲染文件列表。
  ```
  List() {
    ForEach(this.listData, (item: FileListItem, index: number) => {
      ListItem() {
        Column() {
          this.fileListItem(item);
          if (index !== this.listData.length - 1) {
            Divider()
              .strokeWidth(CommonConstants.STROKE_WIDTH)
              .width('60%')
              .margin({ left: CommonConstants.MARGIN_SIXTEEN + CommonConstants.ICON_WIDTH + CommonConstants.MARGIN_SIXTEEN, top: CommonConstants.MARGIN_TWELVE });
          }
        }
        .alignItems(HorizontalAlign.Start)
        .width(CommonConstants.FULL_WIDTH)
      }
      .onClick(() => {
        AppStorage.setOrCreate('fileName', item.fileName);
        AppStorage.setOrCreate('fileDisplayName', item.displayName);
        this.pageInfos.pushPathByName('PdfPage', '');
      });
    });
  }
  .width(`calc(100% - 32vp)`)
  .padding({ left: CommonConstants.PADDING_TWELVE,bottom: CommonConstants.PADDING_TWELVE })
  .borderRadius(CommonConstants.BORDER_RADIUS)
  .backgroundColor($r('app.color.start_window_background'));
  ```

**场景二：PDF文档加载与预览：**

场景描述：

应用加载本地PDF文件，并在页面中使用PdfView组件进行渲染展示，支持自适应宽度显示。

实现原理：

使用PDFKit提供的PdfView组件和PdfController控制器实现PDF文档的加载与渲染。PdfController负责文档的加载和管理，PdfView负责UI层面的展示。由于rawfile目录为只读资源，需先将其拷贝到应用沙箱目录，再通过loadDocument()加载。通过设置pageFit为FIT_WIDTH实现页面自适应宽度。

开发步骤：

1. 创建PdfController和PdfDocument实例。
  ```
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  private pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
  private loadResult: pdfService.ParseResult = pdfService.ParseResult.PARSE_ERROR_FORMAT;
  ```
2. 在aboutToAppear()生命周期中将rawfile资源拷贝到应用沙箱目录，并加载PDF文档。
  ```
  aboutToAppear(): void {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let dir: string = context.filesDir;
    let filePath: string = dir + '/' + AppStorage.get('fileName');
    let res = fileIo.accessSync(filePath);
    if (!res) {
      let content: Uint8Array = context.resourceManager.getRawFileContentSync('rawfile/' + AppStorage.get('fileName'));
      let fdSand =
        fileIo.openSync(filePath, fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.CREATE | fileIo.OpenMode.TRUNC);
      fileIo.writeSync(fdSand.fd, content.buffer);
      fileIo.closeSync(fdSand.fd);
    }
    (async () => {
      await this.controller.loadDocument(filePath);
      this.loadResult = this.pdfDocument.loadDocument(filePath);
    })();
  }
  ```

1. 在UI中使用PdfView组件展示PDF内容。
  ```
  PdfView({
    controller: this.controller,
    pageFit: pdfService.PageFit.FIT_WIDTH,
    showScroll: false,
  })
    .id('pdfview');
  ```

**场景三：PDF转长图（核心场景）：**

场景描述：

用户查看PDF文档后，可将整个PDF文档的所有页面合并为一张长图，便于分享和存档。

实现原理：

通过PdfDocument获取每一页的PdfPage对象，调用getPagePixelMap()获取单页的PixelMap，再通过readPixelsToBuffer()将像素数据读取到ArrayBuffer中。将所有页面的像素数据按顺序写入到一个大的PixelMap（宽度取最大页面宽度，高度为所有页面高度之和），最终得到完整的长图。

开发步骤：

1. 获取PDF所有页面的尺寸信息，计算总高度和最大宽度。
  ```
  this.isConverting = true; // Set the converting state to "converting"
  
  // Get the total page count of the PDF document
  const pageCount = this.pdfDocument.getPageCount();
  
  // Initialize an array to store the actual width and height of each page
  let pageDimensions: Array<HeightAndWidth> = [];
  
  // Iterate over each page to get its actual width and height
  for (let i = 0; i < pageCount; i++) {
    const page = this.pdfDocument.getPage(i);
    const width = page.getWidth();
    const height = page.getHeight();
  
    pageDimensions.push({
      width: width,
      height: height
    });
  }
  
  // Calculate the total height of all pages
  const totalHeight = pageDimensions.reduce((sum, dim) => sum + dim.height, 0);
  
  // Create a large buffer to store the pixel data of all pages
  // Buffer size = max page width * total height * 4 (RGBA format)
  const maxPageWidth = Math.max(...pageDimensions.map(dim => dim.width));
  const combineBuffer = new ArrayBuffer(maxPageWidth * totalHeight * 4);
  ```
2. 创建用于合并的目标PixelMap。
  ```
  // Initialize the PixelMap options
  const opts: image.InitializationOptions = {
    editable: true, // Make the PixelMap editable
    pixelFormat: image.PixelMapFormat.RGBA_8888, // Set the pixel format to RGBA_8888
    size: {
      // Set the PixelMap size
      height: totalHeight, // Total height = sum of all page heights
      width: maxPageWidth // Width = max page width
    }
  };
  
  // Create a new PixelMap to store the pixel data of all pages
  const newPixelMap = await image.createPixelMap(combineBuffer, opts);
  ```
3. 遍历每一页，将像素数据写入合并后的PixelMap。
  ```
  // Iterate over each page and merge its pixel data into newPixelMap
  let currentY = 0; // Current y position for writing
  for (let i = 0; i < pageCount; i++) {
    const page = this.pdfDocument.getPage(i);
    const singlePixel = page.getPagePixelMap();
    const GeneratedDestructObj_1 = pageDimensions[i];
    const pageWidth = GeneratedDestructObj_1.width;
    const pageHeight = GeneratedDestructObj_1.height;
  
    // Initialize the decoding options for a single page
    const singleOpts: image.DecodingOptions = {
      editable: true, // Make the decoded PixelMap editable
      desiredPixelFormat: image.PixelMapFormat.BGRA_8888, // Set the target pixel format to BGRA_8888
      desiredSize: {
        // Set the target size to the actual size of the current page
        width: pageWidth,
        height: pageHeight
      }
    };
  
    // Create a buffer to store the pixel data of the current page
    const pagePixelBuffer =
      new ArrayBuffer(singleOpts.desiredSize!.width * singleOpts.desiredSize!.height * 4);
  
    // Process the pixel data of the current page
    try {
      // Decode the pixel data of the current page into pagePixelBuffer
      singlePixel.readPixelsToBuffer(pagePixelBuffer);
  
      // Define the region describing the position and size of the current page in newPixelMap
      const area: image.PositionArea = {
        pixels: pagePixelBuffer,
        offset: 0,
        stride: pageWidth * 4,
        region: {
          size: {
            height: pageHeight,
            width: pageWidth
          },
          x: 0,
          y: currentY
        }
      };
  
      // Write the pixel data of the current page into newPixelMap
      await newPixelMap.writePixels(area);
  
      // Update currentY to make room for the next page
      currentY += pageHeight;
    } catch (error) {
      hilog.error(0x000, 'testTag', 'Failed to process page %{public}d, error: %{public}s',
        i + 1, JSON.stringify(error));
    }
  }
  ```
4. 将合并后的PixelMap存入AppStorage，跳转到保存页面。
  ```
  this.isConverting = false;
  // Store the final PixelMap in AppStorage
  AppStorage.setOrCreate('pixelMap', newPixelMap);
  
  // Update the page info and add the route
  this.pageInfos.pushPathByName('SavePage', '');
  ```
  转换过程中通过isConverting状态变量控制UI显示Loading动画，避免用户重复点击。

**场景四：长图编码与保存到图库：**

场景描述：

用户将PDF转换为长图后，可在预览页面查看长图效果，并选择将长图保存到系统相册。

实现原理：

通过AppStorage获取上一步生成的PixelMap，使用Image组件直接展示。保存时通过ImagePacker将PixelMap打包为PNG格式的ArrayBuffer，再通过PhotoAccessHelper的createAsset()接口创建相册资源，将数据写入相册。

保存按钮使用系统安全控件SaveButton，用户点击后无需额外弹窗授权即可在临时授权有效期内创建相册资源。本示例在entry/src/main/module.json5中声明了ohos.permission.WRITE_IMAGEVIDEO权限（system_basic级别，ACL权限，需申请），用于将PDF转换后的长图保存至图库。

开发步骤：

1. 在aboutToAppear()中获取PixelMap并预打包为PNG数据。
  ```
  async aboutToAppear(): Promise<void> {
    this.pixelMap = AppStorage.get('pixelMap');
    const imagePackerApi: image.ImagePacker = image.createImagePacker();
    let packOpts: image.PackingOption = { format: 'image/png', quality: 98 };
    imagePackerApi.packToData(this.pixelMap, packOpts)
      .then((data: ArrayBuffer) => {
        this.arrayBuffer = data;
      });
  }
  ```
2. 使用Image组件展示长图预览。
  ```
  Image(this.pixelMap)
    .width(CommonConstants.FULL_WIDTH)
    .height(CommonConstants.FULL_HEIGHT)
    .objectFit(ImageFit.Contain);
  ```
3. 通过SaveButton组件将长图保存到系统相册。
  ```
  SaveButton({ text: SaveDescription.SAVE_TO_GALLERY })
    .fontSize(CommonConstants.SMALL_FONTSIZE)
    .width(`calc(100% - 32vp)`)
    .height(CommonConstants.SAVE_BUTTON_HEIGHT)
    .fontColor(Color.White)
    .onClick(async (_event: ClickEvent, result: SaveButtonOnClickResult) => {
      if (result === SaveButtonOnClickResult.SUCCESS) {
        // savePixelMapToGalleryBySaveButton(this, this.pixelMap)
        let context = this.getUIContext().getHostContext();
        let helper = photoAccessHelper.getPhotoAccessHelper(context);
        // Create the image file via createAsset within 1 minute after onClick (API 20+;
        // 10 seconds for API 19 and earlier); after that the createAsset permission is revoked.
        let uri = await helper.createAsset(photoAccessHelper.PhotoType.IMAGE, 'png');
        // Open the file with the uri; content can be written continuously without time limit
        let file = await fileIo.open(uri, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
        // Write the file
        await fileIo.write(file.fd, this.arrayBuffer);
        // Close the file
        await fileIo.close(file.fd);
        this.pageInfos.clear();
        this.getUIContext().getPromptAction().showToast(
          {
            message: $r('app.string.save_successfully'),
            duration: 2000
          }
        );
      } else {
        this.getUIContext().getPromptAction().showToast({ message: $r('app.string.save_failed') });
      }
    });
  ```
  createAsset()接口需要在SaveButton.onClick回调触发后的临时授权有效期内（API 20及以上版本为1分钟，API 19及以下为10秒）调用，超时后权限自动收回。文件写入过程通过fileIo.open(uri)打开后不受时间限制。

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 权限说明

本示例在entry/src/main/module.json5中声明了以下权限：

| 权限名称 | 权限说明 | 授权方式 | 使用场景 |
| --- | --- | --- | --- |
| ohos.permission.WRITE_IMAGEVIDEO | 允许应用写入媒体图片和视频文件 | system_basic（ACL权限，需申请） | 保存PDF转换后的长图至图库时使用 |

#### 工程目录

应用采用Navigation+NavPathStack的动态路由方案，页面跳转关系如下：

```
├── entry/
│   └── src/main/
│       └─── ets/                          //代码区
│          ├── common/
│          │   └── CommonConstants.ets     // UI 尺寸常量
│          ├── entryability/
│          │   └── EntryAbility.ets        // 应用入口，窗口配置
│          ├── entrybackupability/
│          │   └── EntryBackupAbility.ets  // 数据备份扩展
│          ├── model/
│          │   └── FileList.ets             // 列表数据模型
│          └── pages/
│              ├── HomePage.ets            // 首页（文件管理）
│              ├── PdfPage.ets             // PDF 查看与转长图
│              └── SavePage.ets            // 长图保存
└──entry/src/main/resources                // 应用资源目录
```

#### 参考文档

[PDF Kit简介](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pdf-introduction?ha_source=sousuo&ha_sourceId=89000251)

[Image Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-kit)

[PDF文档加载与预览](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pdf-arkts-pdfview-component#pdfview)

#### 示例代码

[试卷PDF导入与长图导出解决方案示例代码](https://gitcode.com/scenario_samples/Pdf2LongImage)
