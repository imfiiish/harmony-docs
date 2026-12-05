---
title: "基于Video组件播放短视频"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-video-component-short-video
fileName: bpta-video-component-short-video
lang: cn
section: "最佳实践 > 功能开发 > 媒体 > 音频和视频 > 基于Video播放视频系列开发实践"
updated: "2026-11-30 07:58:03"
---
# 基于Video组件播放短视频

#### 概述

短视频通常以移动智能终端为播放载体，通过社交或视频平台快速传播。本文围绕主流短视频应用的常见场景，包括基础播控、横竖屏切换与旋转感知、短视频列表流畅切换、长按视频倍速播放、前后台感知、音量设置、自动连播等，指导开发者基于[Video](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-media-components-video)组件实现短视频播放功能。

- 基础播控
- 横竖屏切换与旋转感知
- 短视频列表流畅切换
- 长按视频倍速播放
- 前后台感知
- 音量设置
- 自动连播

#### 基础播控

#### 场景描述

通过Video组件实现视频基础播放控制能力，包括播放视频、暂停播放等操作。实现效果如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/C7Akb2U-Rpm-mZ93LjGcxA/zh-cn_image_0000002555239530.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BB903E7BE4330553587D15AEBFFC0432BF664CE31B3AF9455C2C981E22CD20E)

#### 实现原理

具体实现原理可参考《基于Video组件播放长视频》的基础播控[实现原理](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-video-component-long-video#section1669421012353)。

#### 开发步骤

具体开发步骤可参考《基于Video组件播放长视频》的基础播控[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-video-component-long-video#section18477202813352)。

#### 横竖屏切换与旋转感知

#### 场景描述

当用户需要全屏播放视频时，可以通过点击按钮全屏播放，或通过旋转设备进行横竖屏切换。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/rusY_VdeTsiUvIU8LGf0ZA/zh-cn_image_0000002585679465.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=59390B836DEEF22DAA62B49C3C23931EA4C197D53A3C4F111407758F336DEA03)

#### 实现原理

- 自动旋转：在module.json5配置文件中配置"orientation"字段，设置自动旋转方向类型为AUTO_ROTATION_RESTRICTED，应用会跟随传感器自动旋转。
  须提前打开设备的控制中心，取消旋转锁定，否则自动旋转不生效。
- 手动切换：通过setPreferredOrientation()设置应用的主窗口显示方向Orientation：
  - USER_ROTATION_LANDSCAPE：旋转到横屏。
  - USER_ROTATION_PORTRAIT：旋转到竖屏。

#### 开发步骤

开发步骤详情可参考《基于Video组件播放长视频》的横竖屏切换和旋转感知[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-video-component-long-video#section3703101910168)。

#### 短视频列表流畅切换

#### 场景描述

在用户上下滑动时，视频能快速切换到下一个或上一个，且加载和播放流畅、无卡顿。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/oEFT9BJXSe6Z3Ijagff-vA/zh-cn_image_0000002555079910.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0E37EE86631BD8BED2E30ADAEC35BBEEA7E882DFC68844D054B011B8A5D9916)

#### 实现原理

设置[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件的[cachedCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#cachedcount15)属性预加载子组件个数，提前加载并缓存下一个视频内容，确保滑动时无卡顿，提升短视频切换的流畅性。

#### 开发步骤

1. 设置Swiper组件预加载子组件个数cachedCount为1，预加载当前、上一个和下一个视频。
  ```
  Swiper(this.swiperController) {
    LazyForEach(new MyDataSource(this.videoInfoList), (item: VideoDataModel, index: number) => {
      VideoPlayer({
        isFullLandscapeScreen: this.isFullLandscapeScreen, // fullLandscapeScreen state
        videoIndex: index, // Video index
        activeIndex: this.currentIndex, // Index of the currently playing video
        screenWidth: this.screenWidth // Screen width
      })
    }, (item: string) => item)
  }
  .cachedCount(CommonConstants.CACHED_COUNT)
  ```
2. 滑动切换视频时，同步更新当前视频的索引值currentIndex，具体步骤请参考自动连播开发步骤的2、3、4。

#### 长按视频倍速播放

#### 场景描述

通过长按屏幕实现视频2倍速播放。如下图所示，长按触屏时，显示"2.0X快进中"，同时视频以2倍速进行播放；抬起后，视频以默认的1倍速进行播放。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/m9qyxIL_T1-mssmoAT9OFQ/zh-cn_image_0000002585799527.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A324167CB343DAAA2A359B4070A623D6B13CEE3D0323BBE7D72D2C7D120D16C)

#### 实现原理

绑定长按手势事件[LongPressGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-longpressgesture)，当用户长按视频边缘时，动态设置[VideoOptions对象说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-media-components-video#videooptions对象说明)中的视频播放倍速currentProgressRate，从而实现视频倍速播放功能。

#### 开发步骤

1. 绑定LongPressGesture长按手势事件，在onAction()方法中设置视频播放倍速值为2倍速，即PlaybackSpeed.Speed_Forward_2_00_X，在onActionEnd()方法中，恢复初始播放速度为PlaybackSpeed.Speed_Forward_1_00_X。具体视频播放倍速选项请参考PlaybackSpeed枚举说明。
  ```
  Column()
    .width('20%')
    .height('100%')
    .gesture(
      LongPressGesture({ repeat: true })
        .onAction((event: GestureEvent | undefined) => {
          // The fast forward icon changes between visible and invisible states.
          this.leftRateOpacity = 1;
          this.rightRateOpacity = 0;
          if (!event) {
            return;
          }
          if (event.repeat) {
            this.isAccelerate = true;
            this.curRate = PlaybackSpeed.Speed_Forward_2_00_X;
            if (!this.isStart) {
              this.isStart = true;
              this.controller.start();
            }
          }
        })
        .onActionEnd(() => {
          this.isAccelerate = false;
          this.curRate = PlaybackSpeed.Speed_Forward_1_00_X;
        })
    );
  ```
2. 同步更新Video组件的currentProgressRate参数，设置视频播放倍速。
  ```
  Video({
    src: this.videoInfoList[this.activeIndex].uri,
    controller: this.controller,
    currentProgressRate: this.curRate
  })
  ```

#### 前后台感知

#### 场景描述

应用从前台切到后台，再从后台切回前台时，能够保持原有进度继续播放原视频。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/H6Gt4JvjQLGJ6FYR3Axx2w/zh-cn_image_0000002555239532.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFC3868647EFA8CAD2B666DD5336AE5A064B5D2EEE24E08ABD8E6C22F1CCFA92)

#### 实现原理

通过[onForeground()](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-lifecycle#onforeground)和[onBackground()](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-lifecycle#onbackground)生命周期方法监听应用前后台状态变化，根据状态变化播放或暂停视频：

- 当应用从前台切到后台时，调用VideoController的pause()方法暂停视频；
- 当应用回到前台时，调用VideoController的start()方法继续播放视频。

#### 开发步骤

1. 在EntryAbility.ets文件中，使用setOrCreate()设置并缓存应用前后台状态isForeGround：
  - 当应用处于前台时，isForeGround为true。
  - 当应用处于后台时，isForeGround为false。
  ```
  onForeground(): void {
    // Ability has brought to foreground
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onForeground');
    AppStorage.setOrCreate('isForeGround', true);
  }
  
  onBackground(): void {
    // Ability has back to background
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onBackground');
    AppStorage.setOrCreate('isForeGround', false);
  }
  ```
2. 在VideoPlayer自定义组件里对状态变量isForeGround添加@Watch装饰器：状态变量更改通知，通过回调函数foregroundStatus监听状态变量的变化。
  ```
  @Watch('foregroundStatus') @StorageLink('isForeGround') isForeGround: boolean = false;
  ```
3. 在回调函数foregroundStatus中调用Video组件的播放/暂停方法，以实现切换到后台时视频暂停播放、切回前台时视频恢复播放。
  ```
  // Perception of foreground and background.
  foregroundStatus() {
    if (this.isForeGround) {
      this.controller.start(); // Start playing when in the foreground.
      this.isStart = true;
    } else {
      this.controller.pause(); // Pause playback when in the background.
      this.isStart = false;
    }
  }
  ```

#### 音量设置

#### 场景描述

音量设置在视频应用中是一种常见功能，允许用户在不离开视频播放界面的情况下，通过长按结合滑动手势即可调节音量，以获得更佳的观看体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/_FTbnHExQj-sM_zYtTlJFg/zh-cn_image_0000002585679469.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDC81C2975D768F7362717E3D8276C332669F4307812596A434214B80E652FFB)

#### 实现原理

系统音量面板[@ohos.multimedia.avVolumePanel (音量面板)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-multimedia-avvolumepanel)提供了展示和调节系统音量的功能。结合[LongPressGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-longpressgesture)长按手势事件和[PanGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pangesture)滑动手势事件，设置滑动方向为竖直方向，长按触屏后，上滑增大音量，下滑减小音量，实现控制系统音量功能。

#### 开发步骤

1. 创建AVVolumePanel系统音量面板。
  ```
  @Prop volume: number = CommonConstants.INITIAL_VOLUME; // volume level
  @Prop volumeVisible: boolean = false; // Whether to show the volume component.
  @Prop isFullLandscapeScreen: boolean = false; // FullLandscapeScreen or not
  
  build() {
    Column() {
      AVVolumePanel({
        volumeLevel: this.volume,
        volumeParameter: {
          position: {
            x: this.isFullLandscapeScreen ? CommonConstants.AV_VOLUME_PANEL_X_IN_FULL :
              CommonConstants.AV_VOLUME_PANEL_X,
            y: this.isFullLandscapeScreen ? CommonConstants.AV_VOLUME_PANEL_Y_IN_FULL :
              CommonConstants.AV_VOLUME_PANEL_Y
          }
        }
      })
        .width(10)
    }
    .visibility(this.volumeVisible ? Visibility.Visible : Visibility.Hidden)
    .height('50%')
  }
  ```
2. 绑定LongPressGesture和PanGesture组合而成的Sequence组合手势。
  - 长按触发LongPressGesture时，显示AVVolumePanel音量调节组件。
    ```
    LongPressGesture({ repeat: true })
      .onAction((event: GestureEvent | undefined) => {
        hilog.info(DOMAIN, 'testTag', '%{public}s', 'LongPressGesture:' + event);
        if (event) {
          this.volumeVisible = true;
        }
      })
      .onActionEnd(() => {
        this.volumeVisible = false;
      }),
    ```
  - 长按后滑动触发PanGesture时，根据手势滑动距离计算并同步刷新音量值volume。
    ```
    // When dragging after a long press, the PanGesture gesture is triggered.
    PanGesture({ direction: PanDirection.Vertical })
      .onActionUpdate((event: GestureEvent) => {
        let curVolume = this.volume - this.getUIContext().vp2px(event.offsetY) / this.windowHeight;
        curVolume = curVolume >= 15.0 ? 15.0 : curVolume;
        curVolume = curVolume <= 0.0 ? 0.0 : curVolume;
        this.volume = curVolume;
      })
      .onActionEnd(() => {
        setTimeout(() => {
          this.volumeVisible = false;
        }, 5000)
      })
    ```

#### 自动连播

#### 场景描述

当前视频播放结束后，播放器将自动加载并播放下一个视频，无需用户手动操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/vniohfxuSky9cvRJXR83iQ/zh-cn_image_0000002555079912.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=878CE270A43EA06C02403E196F88076FA38A69A9F3FD25C2AB16BFA4A0B93E8C)

#### 实现原理

1. 在视频播放结束时，触发onFinish()事件，通过Swiper组件的showNext()切换下一个视频。
2. 在Swiper的onAnimationStart()回调中更新视频索引值。
3. 监听视频索引值变化，使用reset()、start()分别重置和播放视频。

#### 开发步骤

1. 在Video组件的onFinish()事件中，调用Swiper组件的showNext()方法。
  ```
  .onFinish(() => {
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'onFinish and showNext.');
    this.swiperController?.showNext();
  })
  ```
2. 在Swiper组件的onAnimationStart()回调中，更新当前视频的索引值currentIndex。
  ```
  Swiper(this.swiperController) {
    LazyForEach(new MyDataSource(this.videoInfoList), (item: VideoDataModel, index: number) => {
      VideoPlayer({
        isFullLandscapeScreen: this.isFullLandscapeScreen, // fullLandscapeScreen state
        videoIndex: index, // Video index
        activeIndex: this.currentIndex, // Index of the currently playing video
        screenWidth: this.screenWidth // Screen width
      })
    }, (item: string) => item)
  }
  // ...
  .onAnimationStart((index: number, targetIndex: number) => {
    hilog.info(DOMAIN, 'testTag', '%{public}s',
      `onAnimationStart index:${index} , targetIndex: ${targetIndex}`);
    this.currentIndex = targetIndex; // Update current video index.
  })
  ```
3. 在VideoPlayer自定义组件里对状态变量activeIndex添加@Watch装饰器，通过回调函数activeIndexChange监听当前视频的索引值的变化。
  ```
  @Prop @Watch('activeIndexChange') activeIndex: number = 0; // Index of the currently playing video
  ```
4. 在回调函数activeIndexChange中重置播放进度显示值为0，然后依次调用Video组件的reset()、start()方法重置和播放下一个视频。
  ```
  // Monitor the change of activeIndex when the onchange event occurs.
  activeIndexChange() {
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'activeIndexChange.' + this.activeIndex);
    this.currentTime = 0; // Reset currentTime
    this.controller.reset(); // Reset VideoController
    this.controller.start(); // Start playing
  }
  ```

#### 示例代码

- 基于Video组件播放短视频
