---
title: "公共目录文件分片上传和保存"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/filedownloadcontrol-0000002720681848
fileName: filedownloadcontrol-0000002720681848
lang: cn
section: "行业解决方案 > 行业分类 > 金融理财类行业解决方案 > 关键场景示例"
updated: "2026-11-25 03:48:45"
---
# 公共目录文件分片上传和保存

#### 场景介绍

公共目录文件分片上传和保存是应用文件传输的典型场景，如应用根据用户需求将文件可靠保存或上传至公共目录并持续展示进度。

本示例主要基于[请求模块](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request)、[HTTP数据请求](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-http)、[文件选择器](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-picker)、[Socket连接](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-socket)、[文件管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs)和[后台任务管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager)实现多模式文件传输。下载侧组合request.agent、HTTP、RCP、前后台模式和保存目标；上传侧通过HTTP或RCP向应用内回环服务真实发送文件分片，并按当前页签分别展示下载缓存和上传接收目录。

本示例适用于下述场景：

1. 多模式文件下载：组合request.agent、HTTP、RCP三种下载方式，前台或后台运行，以及Picker或Download两种保存目标，共十二种预设场景。
2. 后台下载与进度展示：下载任务在后台运行时申请dataTransfer长时任务，并通过实况窗持续展示下载进度。
3. 分片上传文件：经文件选择器单次选择最多十个文件，按文件大小计算分片，通过HTTP或RCP逐片发送到应用内回环服务。
4. 查看沙箱文件：下载页签展示下载缓存目录，上传页签展示上传接收目录，分别列出文件名与大小。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/i7w3GoY3StmQXk27bHx_Tw/zh-cn_image_0000002793089702.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B99AA9A614787943089C0260B549E2A8C631D872E76D799816327D62844D451)

#### 实现思路

1. 下载页分别保存下载方式、运行方式和目标路径索引，根据三个索引从十二个预设场景中选出当前任务。任务下载期间锁定下拉框，避免运行参数与已启动任务不一致。
  ```
  getSelectedFile(): FileModel {
    const selectedIndex = this.selectedMethodIndex * 4 + this.selectedRunModeIndex * 2 +
      this.selectedTargetIndex;
    return this.fileList[selectedIndex];
  }
  ```

1. request.agent前台下载到Picker目标时直接使用Picker返回的URI；后台任务或Download目标先写入cacheDir，完成后由copySandboxFileToPublicTarget复制到公共目录。HTTP与RCP通过数据回调直接写入Picker返回的目标文件。
  ```
  let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  const srcPath = util.format('%s/%s', context.cacheDir, this.fileName);
  let srcFile: fileIo.File | undefined = undefined;
  let destFile: fileIo.File | undefined = undefined;
  try {
    hilog.info(DOMAIN_ID, TAG, 'copy sandbox file, srcPath: %{public}s, savePath: %{public}s', srcPath, savePath);
    srcFile = fileIo.openSync(srcPath, fileIo.OpenMode.READ_ONLY);
    const fileSize = fileIo.statSync(srcFile.fd).size;
    let arrayBuffer = new ArrayBuffer(fileSize);
    const readLen = fileIo.readSync(srcFile.fd, arrayBuffer);
    if (readLen < fileSize) {
      arrayBuffer = arrayBuffer.slice(0, readLen);
    }
    destFile = fileIo.openSync(savePath, fileIo.OpenMode.CREATE | fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.TRUNC);
    fileIo.writeSync(destFile.fd, arrayBuffer);
  } finally {
    if (srcFile !== undefined) {
      fileIo.closeSync(srcFile);
    }
    if (destFile !== undefined) {
      fileIo.closeSync(destFile);
    }
  }
  ```
2. 上传页使用DocumentViewPicker.select单次选择最多十个文件。任务管理器根据文件大小计算分片，目标约为一百片，单片不超过512KB；接收端单请求上限为2MB。分片收到成功响应后才累计字节数并刷新进度。
  ```
  const remainingBytes = task.totalBytes - task.uploadedBytes;
  const nextChunkSize = Math.min(task.chunkSize, remainingBytes);
  let chunkBuffer = new ArrayBuffer(nextChunkSize);
  const readLength = fileIo.readSync(task.fileDescriptor, chunkBuffer, {
    offset: task.uploadedBytes,
    length: nextChunkSize
  });
  if (readLength <= 0) {
    this.failTask(task, this.getString('upload_error_read_chunk'));
    return;
  }
  if (readLength < nextChunkSize) {
    chunkBuffer = chunkBuffer.slice(0, readLength);
  }
  
  const chunkOffset = task.uploadedBytes;
  await this.sendChunk(task, chunkBuffer, chunkOffset);
  if (!this.isActiveTask(task, generation)) {
    return;
  }
  
  task.uploadedBytes += readLength;
  task.uploadedChunks = Math.min(task.totalChunks, Math.ceil(task.uploadedBytes / task.chunkSize));
  task.progress = Math.min(100, Math.round(task.uploadedBytes * 100 / task.totalBytes));
  ```
3. 分片请求头携带任务标识、文件名、分片偏移和文件总大小。选择HTTP时通过http.createHttp().request发送，选择RCP时使用session.fetch，两条链路都以2xx响应作为当前分片成功条件。
  ```
  private async sendChunk(task: UploadRuntimeTask, chunk: ArrayBuffer, offset: number): Promise<void> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/octet-stream',
      'Content-Length': chunk.byteLength.toString(),
      'Connection': 'close',
      'X-Upload-Task-Id': task.id.toString(),
      'X-File-Name': encodeURIComponent(task.fileName),
      'X-Chunk-Offset': offset.toString(),
      'X-Total-Size': task.totalBytes.toString(),
      'X-Upload-Mode': task.uploadMode
    };
    if (task.uploadMode === UploadMode.RCP) {
      await this.sendChunkByRcp(headers, chunk);
      return;
    }
    await this.sendChunkByHttp(headers, chunk);
  }
  ```
4. 本地接收服务监听127.0.0.1。服务校验请求参数，再将分片按偏移写入filesDir/received_uploads并返回落盘路径。全部分片发送成功后，上传任务才进入完成状态并记录接收路径。
  ```
  const savePath = this.getSavedPath(taskId, fileName);
  const openMode = offset === 0 ?
    fileIo.OpenMode.CREATE | fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.TRUNC :
    fileIo.OpenMode.CREATE | fileIo.OpenMode.WRITE_ONLY;
  let destination: fileIo.File | undefined = undefined;
  try {
    destination = fileIo.openSync(savePath, openMode);
    const writtenBytes = fileIo.writeSync(destination.fd, body, {
      offset: offset,
      length: body.byteLength
    });
    if (writtenBytes !== body.byteLength) {
      throw new Error(`partial sandbox write: ${writtenBytes}/${body.byteLength}`);
    }
    hilog.info(DOMAIN_ID, TAG,
      'saved upload chunk task=%{public}d offset=%{public}d size=%{public}d total=%{public}d path=%{public}s',
      taskId, offset, body.byteLength, totalSize, savePath);
  } finally {
    if (destination !== undefined) {
      fileIo.closeSync(destination);
    }
  }
  ```
5. 文件查看入口根据当前页签传入showReceivedUploads。下载页签调用listFiles扫描cacheDir，上传页签调用listReceivedUploadFiles扫描filesDir/received_uploads，避免混淆两类沙箱文件。扫描时只保留普通文件，系统生成的缓存目录不会出现在列表中；列表为空时不渲染列表区域。
  ```
  this.fileList = this.showReceivedUploads ? fileUtils.listReceivedUploadFiles() : fileUtils.listFiles();
  this.fileList.forEach((file: string, index: number) => {
    let parts: string[] = file.split(',');
    this.filesName[index] = parts[Constants.PART_FIRST];
    this.filesSize[index] = parts[Constants.PART_LAST];
  });
  ```
6. 前后台传输通过startBackgroundRunning申请dataTransfer长时任务，并使用系统返回的通知标识发布实况窗进度。传输队列空闲后停止对应长时任务。
  ```
  const result = await backgroundTaskManager.startBackgroundRunning(
    context,
    ['dataTransfer'],
    wantAgentObj
  );
  UploadBackgroundKeeper.notificationId = result.notificationId;
  UploadBackgroundKeeper.continuousTaskId = result.continuousTaskId ?? 0;
  ```

- 示例下载地址由资源项test_url提供，运行前需确认设备可以访问该地址。
- 上传接收服务运行在应用自身进程中，进程退出后服务停止，不等同于独立远端服务。
- 当前上传页展示真实分片进度和接收路径，并支持清理已结束任务。

#### 环境准备

- 本示例支持API Version 24 Release及以上版本。
- 本示例支持HarmonyOS 6.1.1 Release SDK及以上版本。
- 本示例需要使用DevEco Studio 6.1.1 Release及以上版本进行编译运行。

#### 权限说明

访问网络权限：[ohos.permission.INTERNET](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissioninternet)。

保持后台运行权限：[ohos.permission.KEEP_BACKGROUND_RUNNING](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionkeep_background_running)。

#### 工程目录

```
├──entry/src/main
│  ├──module.json5                            // 声明入口能力、后台模式与应用权限
│  ├──ets
│  │  ├──components
│  │  │  ├──DownloadedFile.ets                // 展示沙箱文件名称与大小
│  │  │  ├──FileItem.ets                      // 执行下载矩阵、目标落盘与进度控制
│  │  │  └──UploadPanel.ets                   // 选择上传协议并展示真实分片进度
│  │  ├──constant
│  │  │  └──Constants.ets                     // 定义下载状态、协议模式与路径常量
│  │  ├──entryability
│  │  │  └──EntryAbility.ets                  // 初始化主窗口、避让区与入口页面
│  │  ├──entrybackupability
│  │  │  └──EntryBackupAbility.ets            // 提供应用数据备份与恢复扩展能力
│  │  ├──model
│  │  │  ├──FileModel.ets                     // 描述下载协议、运行方式与保存目标
│  │  │  └──UploadTaskManager.ets             // 管理分片读取、协议发送与上传状态
│  │  ├──pages
│  │  │  ├──DownloadedFilePage.ets            // 按当前页签展示对应沙箱文件
│  │  │  └──DownloadFilePage.ets              // 组合下载参数并切换上传下载页签
│  │  └──utils
│  │     ├──AppRouter.ets                     // 管理导航栈与页面跳转
│  │     ├──BackgroundTransferKeeper.ets      // 管理下载长时任务与实况窗进度
│  │     ├──FileUtil.ets                      // 分别扫描下载缓存和上传接收目录
│  │     ├──LocalProxyServer.ets              // 保留本地下载代理转发实现
│  │     ├──LocalUploadServer.ets             // 接收回环分片并写入上传沙箱目录
│  │     └──UploadBackgroundKeeper.ets        // 管理上传长时任务与实况窗进度
│  └──resources                               // 存放页面文案、尺寸、颜色与图标资源
└──screenshots
   └──fileDownload.gif                        // 展示文件传输页面运行效果
```

#### 参考文档

- 请求模块
- HTTP数据请求
- 文件选择器
- Socket连接
- 文件管理
- 后台任务管理

#### 示例代码

[公共目录文件分片上传和保存示例代码](https://gitcode.com/scenario_samples/FileDownloadControl)
