---
title: "视频剪辑-添加画中画"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/video_edit_pip_window-0000002395437788
fileName: video_edit_pip_window-0000002395437788
lang: cn
section: "行业解决方案 > 行业分类 > 拍摄美化类行业解决方案 > 关键场景示例"
updated: "2026-11-06 04:34:26"
---
# 视频剪辑-添加画中画

#### 场景介绍

在视频剪辑时，将一个视频以画中画形式嵌入到另一个视频中，示例覆盖了从选片、预览、调整到导出、保存的完整编辑链路。

本示例基于[PhotoViewPicker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoviewpicker)获取图库视频，使用[滑动](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pangesture)和[捏合](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pinchgesture)手势调整画中画视频的位置与大小，结合[AVPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer)与[XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-xcomponent)预览当前视频，通过第三方库[mp4parser](https://ohpm.openharmony.cn/#/cn/detail/@ohos%2Fmp4parser)合成新视频并使用[photoAccessHelper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper)将新视频保存至图库。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/_BFDJdthQ0GCdUtUEuUcPg/zh-cn_image_0000002781682688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CB4D019E8175E71406AB3E071910BAD11EF24AC5FEAE0254DB1F6D6A6B802D2)

#### 实现思路

1. 通过PhotoViewPicker选择图库中的视频。选择器返回的是图库中的URI，不能直接用于播放与合成，因此将其拷贝到应用缓存目录下，后续的播放、抽帧与合成均基于该沙箱副本进行。每次仅允许选择一段视频，视频文件以时间戳重命名后写入缓存目录，避免与历史文件产生冲突。
  ```
  async photoPick() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
    photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.VIDEO_TYPE;
    photoSelectOptions.maxSelectNumber = 1;
    let photoPicker = new photoAccessHelper.PhotoViewPicker();
    photoPicker.select(photoSelectOptions).then(async (photoSelectResult: photoAccessHelper.PhotoSelectResult) => {
      hilog.info(DOMAIN, 'testTag', 'PhotoViewPicker.select successfully, PhotoSelectResult uri: %{public}s',
        JSON.stringify(photoSelectResult));
      let file = fs.openSync(photoSelectResult.photoUris[0]);
      const DATE_STR = (new Date().getTime()).toString();
      let newPath = context.cacheDir + `/${DATE_STR + file.name}`;
      try {
        // Temporary file directory
        fs.copyFileSync(file.fd, newPath);
        this.filePath = newPath;
      } catch (error) {
        let err: BusinessError = error as BusinessError;
        hilog.error(DOMAIN, 'testTag', 'PhotoViewPicker failed with err: %{public}s', JSON.stringify(err));
      } finally {
        fs.closeSync(file);
      }
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, 'testTag', 'PhotoViewPicker.select failed with err: %{public}s', JSON.stringify(err));
    });
  }
  ```

1. 通过滑动和捏合手势，调整画中画视频播放组件的位置与大小。拖动时更新偏移量并通过translate属性应用到组件上，捏合时按累积缩放比例更新缩放值并通过scale属性应用到组件上，拖动过程中会对坐标做边界检查，防止画中画窗口被拖出预览区域。画中画窗口只有在成功添加画中画视频后才会显示，位置与缩放比例在导出时参与合成参数的计算。
  ```
  XComponent({
    type: XComponentType.SURFACE,
    controller: this.xComponentController2
  })
    .width(this.pipDisplayWidth)
    .height(this.pipDisplayHeight)
    .zIndex(3)
    .onLoad(() => {
      this.surfaceId = this.xComponentController2.getXComponentSurfaceId();
      this.player.setSurfaceID(this.surfaceId);
      this.player.avPlayerFdSrc(Constants.AVPLAYER_NAME_PIP);
    })
    .translate({ x: this.offsetX, y: this.offsetY })
    .scale({ x: this.scaleValue, y: this.scaleValue })
    .gesture(
      GestureGroup(GestureMode.Exclusive,
        PanGesture()
          .onActionStart(() => {
            this.startX = this.offsetX;
            this.startY = this.offsetY;
          })
          .onActionUpdate((event: GestureEvent) => {
            // Update the component position based on the offset
            this.offsetX = this.startX + event.offsetX;
            this.offsetY = this.startY + event.offsetY;
            // Check whether the coordinates exceed the bounded area; reassign if exceeded
            if (this.offsetX <= this.minX) {
              this.offsetX = this.minX;
            }
            if (this.offsetX >= this.maxX) {
              this.offsetX = this.maxX;
            }
            if (this.offsetY <= this.minY()) {
              this.offsetY = this.minY();
            }
            if (this.offsetY >= this.maxY()) {
              this.offsetY = this.maxY();
            }
          }),
        PinchGesture({ fingers: 2 })
          .onActionUpdate((event: GestureEvent) => {
            this.scaleValue = this.pinchValue * event.scale; // Accumulated scale ratio
          })
          .onActionEnd(() => {
            this.pinchValue = this.scaleValue;
          })
      )
    );
  ```

1. 结合AVPlayer与XComponent播放视频。XComponent在加载完成时获取SurfaceId并交给AVPlayer渲染画面，AVPlayer通过设置播放地址加载沙箱副本中的视频文件，两路播放器实例协同工作实现基础视频与画中画视频的同步播放。播放过程中可以通过播放按钮控制两路视频同步播放或同步暂停。
  ```
  XComponent({
    type: XComponentType.SURFACE,
    controller: this.xComponentController1
  })
    .width(this.basicDisplayWidth)
    .height(this.basicDisplayHeight)
    .margin({ left: this.basicOffsetX, top: this.basicOffsetY })
    .zIndex(1)
    .onLoad(() => {
      this.surfaceId = this.xComponentController1.getXComponentSurfaceId();
      this.player.setSurfaceID(this.surfaceId);
      this.player.avPlayerFdSrc(Constants.AVPLAYER_NAME_BASIC);
    });
  ```
  ```
  // The following demo uses the resource management interface to play a media resource packaged
  // in the HAP via the fdSrc attribute.
  async avPlayerFdSrc(selection: string) {
    // Create an avPlayer instance
    let avPlayer: media.AVPlayer = await media.createAVPlayer();
    // Create the state machine change callback
    if (selection === Constants.AVPLAYER_NAME_BASIC) {
      this.setAVPlayerCallback(avPlayer, true);
    } else if (selection === Constants.AVPLAYER_NAME_PIP) {
      this.setAVPlayerCallback(avPlayer, false);
    }
    // Obtain the media resource playback address through the getRawFd interface
    // of the resourceManager member of UIAbilityContext.
    // The return type is {fd, offset, length}; fd is the HAP package fd address,
    // offset is the media resource offset, and length is the playback length.
    let filePath: string = '';
    if (selection === Constants.AVPLAYER_NAME_BASIC) {
      filePath = AppStorage.get(Constants.BASIC_FILE_PATH) as string;
    } else if (selection === Constants.AVPLAYER_NAME_PIP) {
      filePath = AppStorage.get(Constants.PIP_FILE_PATH) as string;
    }
    // Open the file to obtain the fd
    let file = await fileIo.open(filePath, fileIo.OpenMode.READ_ONLY);
    let fdPath = `fd://${file.fd}`;
    avPlayer.url = fdPath;
    if (selection === Constants.AVPLAYER_NAME_BASIC) {
      AVPlayer.avPlayerBasic = avPlayer;
    } else if (selection === Constants.AVPLAYER_NAME_PIP) {
      AVPlayer.avPlayerPip = avPlayer;
    }
  }
  ```
2. 使用第三方库mp4parser合成视频。合成时先根据画中画窗口当前的缩放比例与偏移量换算出FFmpeg命令中所需的缩放高度与叠加位置参数，再拼接出完整的FFmpeg命令并执行，将两路视频合成为一路新视频，合成结果通过回调函数返回。合成过程中会展示加载弹窗提示用户等待，合成成功或失败均会给出相应的提示信息。
  ```
  videoMerge() {
    // Write to the sandbox path
    let sandboxPath1 = AppStorage.get(Constants.BASIC_FILE_PATH) as string;
    let sandboxPath2 = AppStorage.get(Constants.PIP_FILE_PATH) as string;
    const DATE_STR = (new Date().getTime()).toString();
    let fileName = 'merged.mp4';
    // Define the output path
    this.outputPath = this.ctx.cacheDir + util.format('/%s%s', DATE_STR, fileName);
    // Define the callback function
    let callBack: ICallBack = {
      callBackResult: async (code: number) => {
        PromptActionUtil.closeDialog();
        if (code === 0) {
          hilog.info(DOMAIN, 'testTag', '%{public}s', '导出成功');
          this.uiContext.getPromptAction().showToast({ message: $r('app.string.export_success') });
          await this.saveVideoToGallery(this.outputPath);
        } else {
          hilog.error(DOMAIN, 'testTag', '%{public}s', '导出失败');
          this.uiContext.getPromptAction().showToast({ message: $r('app.string.export_failed') });
        }
      }
    };
    // Original pixel size of the base video
    let basicVideoWidth: number = this.basicVideoWidth;
    let basicVideoHeight: number = this.basicVideoHeight;
    if (basicVideoWidth <= 0 || basicVideoHeight <= 0) {
      basicVideoWidth = this.basicDisplayWidth;
      basicVideoHeight = this.basicDisplayHeight;
    }
    // Size of the pip window after the pinch scaling
    let scaledPipHeight: number = this.pipDisplayHeight * this.scaleValue;
    // Top-left corner of the scaled pip window, relative to the displayed base video
    let adjustX: number = this.offsetX - (this.pinchValue - 1) * this.pipDisplayWidth / 2 - this.basicOffsetX;
    let adjustY: number = this.offsetY - (this.pinchValue - 1) * this.pipDisplayHeight / 2 - this.basicOffsetY;
    // Map the displayed position and size to pixel position and size of the base video
    let overlayX: number = Math.round(adjustX / this.basicDisplayWidth * basicVideoWidth);
    let overlayY: number = Math.round(adjustY / this.basicDisplayHeight * basicVideoHeight);
    let overlayHeight: number =
      Math.max(2, Math.round(scaledPipHeight / this.basicDisplayHeight * basicVideoHeight));
    // Build the FFmpeg command; the pip video is scaled keeping its original aspect ratio
    let ffmpegCmd = `ffmpeg -i ${sandboxPath1} -i ${sandboxPath2} -filter_complex` +
      ` "[1]scale=-2:${overlayHeight}[pip];[0][pip]overlay=${overlayX}:${overlayY}" -c:a copy ${this.outputPath}`;
    // Execute the merge operation
    MP4Parser.ffmpegCmd(ffmpegCmd, callBack);
  }
  ```
3. 通过photoAccessHelper将视频保存至图库。先通过系统保存对话框让用户确认保存操作，再将合成后的视频从应用沙箱路径拷贝到用户选择的目标位置，保存完成后清理沙箱中的临时文件。该方式基于系统的安全访问机制，不需要申请媒体库读写权限即可完成保存。
  ```
  async saveVideoToGallery(filePath: string) {
    const SANDBOX_PATH = filePath; // Sandbox path
    const SRC_URI = fileUri.getUriFromPath(SANDBOX_PATH); // Convert to URI
    let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(this.ctx);
    let photoCreationConfigs: photoAccessHelper.PhotoCreationConfig[] = [
      {
        title: 'merged', // File name after saving
        fileNameExtension: 'mp4',
        photoType: photoAccessHelper.PhotoType.VIDEO,
        subtype: photoAccessHelper.PhotoSubtype.DEFAULT
      }
    ];
    const DES_FILE_URIS = await phAccessHelper.showAssetsCreationDialog(
      [SRC_URI], // Pass in the converted URI
      photoCreationConfigs
    );
    if (DES_FILE_URIS.length > 0) {
      // Write the sandbox video to the target URI
      const SRC_FILE = fs.openSync(SANDBOX_PATH, fs.OpenMode.READ_ONLY);
      const DES_FILE = fs.openSync(DES_FILE_URIS[0], fs.OpenMode.WRITE_ONLY);
      try {
        fs.copyFileSync(SRC_FILE.fd, DES_FILE.fd);
      } catch (err) {
        hilog.error(DOMAIN, 'testTag', '%{public}s', 'Save failed: %{public}s', JSON.stringify(err));
      } finally {
        fs.closeSync(SRC_FILE);
        fs.closeSync(DES_FILE);
        fs.unlinkSync(filePath);
        this.outputPath = '';
      }
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Save video success');
    }
  }
  ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 工程目录

```
├──entry/src/main/ets
│  ├──common
│  │  └──Constants.ets            // 全局常量定义
│  ├──components
│  │  └──Home.ets                 // 首页组件
│  ├──entryability
│  │  └──EntryAbility.ets         // 应用入口，初始化窗口与断点监听
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets
│  ├──model
│  │  ├──BottomTabModel.ets       // 底部导航栏按钮模型
│  │  └──CoverMockModel.ets       // 封面模拟数据
│  ├──pages
│  │  ├──EditPage.ets             // 视频编辑页，预览、手势调整与导出
│  │  └──HomePage.ets             // 应用首页
│  └──utils
│     ├──AdaptiveSize.ets         // 断点尺寸适配工具
│     ├──AppRouter.ets            // 页面路由工具
│     ├──AVPlayer.ets             // 双路播放器封装
│     ├──BreakpointManager.ets    // 窗口断点管理
│     ├──DisplayUtil.ets          // 屏幕信息获取工具
│     └──PromptActionUtil.ets     // 弹窗与提示工具
└──entry/src/main/resources       // 应用资源目录
```

#### 参考文档

[Class(PhotoViewPicker)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoviewpicker)

[Interface(AVPlayer)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer)

[XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-xcomponent)

[@ohos/mp4parser](https://ohpm.openharmony.cn/#/cn/detail/@ohos%2Fmp4parser)

[Interface(PhotoAccessHelper)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper)

[PanGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pangesture)

[PinchGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pinchgesture)

#### 示例代码

[视频剪辑-添加画中画示例代码](https://gitcode.com/scenario_samples/VideoEditPiPWindow)
