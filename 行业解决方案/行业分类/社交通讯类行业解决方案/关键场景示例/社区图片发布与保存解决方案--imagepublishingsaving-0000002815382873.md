---
title: "社区图片发布与保存解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/imagepublishingsaving-0000002815382873
fileName: imagepublishingsaving-0000002815382873
lang: cn
section: "行业解决方案 > 行业分类 > 社交通讯类行业解决方案 > 关键场景示例"
updated: "2026-11-11 09:42:31"
---
# 社区图片发布与保存解决方案

#### 场景介绍

在社区图文动态场景中，围绕图片选发、预览、保存的高频操作，本方案提供相册选图、发布上传、图片预览、动态存图全链路能力：

- 相册选图：多选系统相册图片用于图文编辑创作，通过 PhotoViewPicker 接管授权，运行时无需申请媒体库整库权限，减少权限弹窗打扰。
- 发布上传：提交动态时在子线程按统一画质标准异步压缩图片，不阻塞页面交互，平衡图片质量和上传速度。
- 图片预览：预览组件读取图片 EXIF 方向信息自动矫正，避免图片颠倒、旋转异常。
- 动态存图：浏览动态支持单张、批量保存图片到系统图库，依托 SaveButton 与系统弹窗完成授权，批量保存仅一次确认，保存后图库即时生效。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/aT_pWwirQyyaHUBuxQ1Fhg/zh-cn_image_0000002786343824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=15B4BDF2E7AE01BB46D2D4BBE87CAD8201FEC723AAA0D678E87F0A5F8B9EFDFA)

#### 实现思路

1. 免权限选图与显式尺寸缩略图
  选图用[photoAccessHelper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper)的 PhotoViewPicker 拉起系统选图器，无需用户授权即可多选，选图结果自带临时读授权，运行时不弹窗申请媒体库整库权限。缩略图通过 getThumbnail 显式传入目标宽高，按展示规格获取对应清晰度的缩略图。
  ```
  export async function fetchPhotoBrief(context: common.UIAbilityContext, uri: string,
    thumbSize: number): Promise<PhotoBriefInfo> {
    const helper: photoAccessHelper.PhotoAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
    const predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
    predicates.equalTo('uri', uri);
    const fetchOption: photoAccessHelper.FetchOptions = {
      fetchColumns: [],
      predicates: predicates
    };
    // Fetch the photo asset by uri
    const fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> =
      await helper.getAssets(fetchOption);
    const asset: photoAccessHelper.PhotoAsset = await fetchResult.getFirstObject();
    // Request the thumbnail with an explicit size for grid display
    const size: image.Size = { width: thumbSize, height: thumbSize };
    const thumb: image.PixelMap = await asset.getThumbnail(size);
    const brief: PhotoBriefInfo = new PhotoBriefInfo();
    brief.displayName = asset.displayName;
    brief.thumbPixelMap = thumb;
    return brief;
  }
  ```
2. 发布压缩有基准且不占主线程
  默认发布链路自动压缩，压缩有统一的画质基准：最长边按展示规格设上限（本示例 1920），JPEG quality 不低于 80。压缩入口 compressImageForPublish 在主线程创建 taskpool.Task 交给[taskpool](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-taskpool)调度，@Concurrent 修饰的 compressImageInTaskpool 在子线程利用[multimedia.image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-image)接口完成解码、缩放、重编码，全程不阻塞主线程。勾选"原图"后跳过缩放与格式转换，原件直传并保留 EXIF 方向元数据，与压缩链路互不混淆。
  ```
  @Concurrent
  async function compressImageInTaskpool(fd: number, longEdgeLimit: number, jpegQuality: number): Promise<ArrayBuffer> {
    const imageSource: image.ImageSource = image.createImageSource(fd);
    try {
      const pixelMap: image.PixelMap = await imageSource.createPixelMap();
      const info: image.ImageInfo = await pixelMap.getImageInfo();
      const longEdge: number = Math.max(info.size.width, info.size.height);
      // Scale down only when the long edge exceeds the display limit
      if (longEdge > longEdgeLimit) {
        const ratio: number = longEdgeLimit / longEdge;
        await pixelMap.scale(ratio, ratio);
      }
      const packer: image.ImagePacker = image.createImagePacker();
      try {
        // Re-encode as JPEG with the baseline quality
        const packed: ArrayBuffer = await packer.packToData(pixelMap, { format: 'image/jpeg', quality: jpegQuality });
        return packed;
      } finally {
        packer.release();
        pixelMap.release();
      }
    } finally {
      imageSource.release();
    }
  }
  ```
3. EXIF 方向自动适配与长按保存入口
  全屏预览由 fullScreenPreview Builder 承载，进入多选模式时切换为 multiSelectOverlay Builder。预览 Image 设置 orientation(ImageRotateOrientation.AUTO) 按 EXIF 方向元数据自动旋转展示；draggable(false) 关闭系统默认的长按拖拽，配合自定义长按手势，长按 500ms 弹出保存面板。
  ```
  @Builder
  fullScreenPreview() {
    Stack({ alignContent: Alignment.Bottom }) {
      if (this.selectMode) {
        this.multiSelectOverlay();
      } else {
        // ...
        Image(this.getPreviewSource())
          .objectFit(ImageFit.Contain)
          // Rotate automatically according to the EXIF orientation metadata
          .orientation(ImageRotateOrientation.AUTO)
          .draggable(false)
          // ...
          .gesture(
            GestureGroup(GestureMode.Parallel,
              // Long press 500 ms to open the save panel
              LongPressGesture({ repeat: false, duration: 500 })
                .onAction(() => {
                  this.showSaveSheet = true;
                }),
  ```
4. 保存写入媒体库、三种免写权限链路
  图片统一写入媒体库，保存后图库立即可见，三种链路的写库授权均来自安全控件点击或系统保存弹窗，运行时不弹窗申请媒体库写权限：
  - 链路一：SaveButton 一键存图。安全控件点击即完成临时授权（无弹窗），授权后通过 createAsset 创建媒体库目标文件，原件逐字节复制、EXIF 完整保留。
    ```
    export async function saveOriginalToGallery(context: common.UIAbilityContext, sourceUri: string,
      displayName: string): Promise<void> {
      let extension: string = 'jpg';
      if (displayName.includes('.')) {
        extension = displayName.substring(displayName.lastIndexOf('.') + 1).toLowerCase();
      }
      const helper: photoAccessHelper.PhotoAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
      // Create the target image file via createAsset within one minute after the SaveButton click
      const targetUri: string = await helper.createAsset(photoAccessHelper.PhotoType.IMAGE, extension);
      // Copy the original file byte by byte (writing through fds is not limited by the authorization window)
      const srcFile: fs.File = fs.openSync(sourceUri, fs.OpenMode.READ_ONLY);
      const destFile: fs.File = fs.openSync(targetUri, fs.OpenMode.READ_WRITE | fs.OpenMode.CREATE);
      try {
        fs.copyFileSync(srcFile.fd, destFile.fd);
      } finally {
        fs.closeSync(srcFile);
        fs.closeSync(destFile);
      }
    }
    ```
  - 链路二：长按面板普通按钮单张保存。普通按钮没有安全控件授权，先将原件复制到沙箱临时文件供系统弹窗预览，再经 showAssetsCreationDialog 系统弹窗授权，用户确认后逐字节写入媒体库，用户取消则不提示失败。
    ```
    async function saveTempToGalleryWithDialog(context: common.UIAbilityContext, tempPath: string,
      extension: string): Promise<boolean> {
      const srcFileUri: string = fileUri.getUriFromPath(tempPath);
      const helper: photoAccessHelper.PhotoAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
      const configs: Array<photoAccessHelper.PhotoCreationConfig> = [{
        fileNameExtension: extension,
        photoType: photoAccessHelper.PhotoType.IMAGE
      }];
      const desFileUris: Array<string> = await helper.showAssetsCreationDialog([srcFileUri], configs);
      if (desFileUris.length === 0) {
        return false;
      }
      const srcFile: fs.File = fs.openSync(tempPath, fs.OpenMode.READ_ONLY);
      const destFile: fs.File = fs.openSync(desFileUris[0], fs.OpenMode.READ_WRITE | fs.OpenMode.CREATE);
      try {
        fs.copyFileSync(srcFile.fd, destFile.fd);
      } finally {
        fs.closeSync(srcFile);
        fs.closeSync(destFile);
      }
      return true;
    }
    ```
  - 链路三：多选批量保存。全部 URI 一次性传给批量接口，一次弹窗授权整批图片，用户确认后逐张写入媒体库。
    ```
    export async function saveBatchWithCreationDialog(context: common.UIAbilityContext,
      sources: Array<BatchImageSource>): Promise<boolean> {
      if (sources.length === 0) {
        return false;
      }
      const tempPaths: Array<string> = [];
      const extensions: Array<string> = [];
      try {
        // Step 1: write all selected sources into sandbox temp files for dialog preview
        for (const source of sources) {
          const res: Resource | undefined = source.res;
          let extension: string = 'jpg';
          if (res !== undefined) {
            extension = 'png';
          } else if (source.displayName.includes('.')) {
            extension = source.displayName.substring(source.displayName.lastIndexOf('.') + 1).toLowerCase();
          }
          const tempPath: string = `${context.tempDir}/batch_temp_${Date.now()}_${tempPaths.length}.${extension}`;
          if (res !== undefined) {
            const content: Uint8Array = context.resourceManager.getMediaContentSync(res.id, 0);
            const tempFile: fs.File = fs.openSync(tempPath, fs.OpenMode.READ_WRITE | fs.OpenMode.CREATE);
            try {
              fs.writeSync(tempFile.fd, content.buffer);
            } finally {
              fs.closeSync(tempFile);
            }
          } else {
            const srcFile: fs.File = fs.openSync(source.sourceUri, fs.OpenMode.READ_ONLY);
            const tempFile: fs.File = fs.openSync(tempPath, fs.OpenMode.READ_WRITE | fs.OpenMode.CREATE);
            try {
              fs.copyFileSync(srcFile.fd, tempFile.fd);
            } finally {
              fs.closeSync(srcFile);
              fs.closeSync(tempFile);
            }
          }
          tempPaths.push(tempPath);
          extensions.push(extension);
        }
        // Step 2: pass all uris to the batch interface at once, one dialog saves N pictures
        const srcFileUris: Array<string> = [];
        const configs: Array<photoAccessHelper.PhotoCreationConfig> = [];
        for (let i = 0; i < tempPaths.length; i++) {
          srcFileUris.push(fileUri.getUriFromPath(tempPaths[i]));
          const config: photoAccessHelper.PhotoCreationConfig = {
            fileNameExtension: extensions[i],
            photoType: photoAccessHelper.PhotoType.IMAGE
          };
          configs.push(config);
        }
        const helper: photoAccessHelper.PhotoAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
        const desFileUris: Array<string> = await helper.showAssetsCreationDialog(srcFileUris, configs);
        if (desFileUris.length === 0) {
          return false;
        }
        // Step 3: copy each file byte by byte to the target uri (the media library refreshes after all fds are closed)
        for (let i = 0; i < tempPaths.length && i < desFileUris.length; i++) {
          const srcFile: fs.File = fs.openSync(tempPaths[i], fs.OpenMode.READ_ONLY);
          const destFile: fs.File = fs.openSync(desFileUris[i], fs.OpenMode.READ_WRITE | fs.OpenMode.CREATE);
          try {
            fs.copyFileSync(srcFile.fd, destFile.fd);
          } finally {
            fs.closeSync(srcFile);
            fs.closeSync(destFile);
          }
        }
        return true;
      } finally {
        // Clean up all temp files
        for (const tempPath of tempPaths) {
          fs.unlinkSync(tempPath);
        }
      }
    }
    ```

#### 环境准备

- 本示例基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。
- 本示例兼容 API Version 20 Release 及以上版本设备运行。

#### 权限说明

- 读取公共目录图片视频权限：ohos.permission.READ_IMAGEVIDEO。
- 修改公共目录图片视频权限：ohos.permission.WRITE_IMAGEVIDEO。

#### 工程目录

```
├──entry/src/main/ets                         // 代码区
│  ├──components
│  │  ├──AddPic.ets                           // 发布页图片九宫格组件
│  │  ├──ImageInfo.ets                        // 主页图片组件
│  │  ├──InteractiveInfo.ets                  // 主页交互组件
│  │  ├──MainTextArea.ets                     // 编辑输入组件
│  │  └──UserInfo.ets                         // 主页用户组件
│  ├──constants
│  │  ├──CommonConstants.ets                  // 公共常量
│  │  └──StyleConstants.ets                   // 样式常量
│  ├──entryability
│  │  └──EntryAbility.ets                     // 入口Ability
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets               // 备份扩展Ability
│  ├──model
│  │  └──PostImageInfo.ets                    // 发布数据模型
│  ├──pages
│  │  ├──MainPage.ets                         // 社区主页
│  │  └──PostingPage.ets                      // 发布动态页面
│  ├──utils
│  │  ├──FileUtil.ets                         // 系统选图器工具类
│  │  ├──ListOptionUtils.ets                  // 首选项键名
│  │  ├──MediaUtil.ets                        // 图片压缩与保存工具类
│  │  └──PreferenceUtils.ets                  // 首选项工具类
│  └──viewmodel
│     ├──AppUiState.ets                       // 全局共享UI状态单例
│     └──ImageData.ets                        // 主页视图数据
└──entry/src/main/resources                   // 应用资源目录
```

#### 参考文档

- @ohos.file.photoAccessHelper (相册管理模块)。
- @ohos.multimedia.image (图片处理)。
- @ohos.taskpool (启动任务池)。
- @ohos.data.preferences (用户首选项)。
- SaveButton。

#### 示例代码

[社区图片发布与保存解决方案示例代码](https://gitcode.com/scenario_samples/ImagePublishingSaving)
