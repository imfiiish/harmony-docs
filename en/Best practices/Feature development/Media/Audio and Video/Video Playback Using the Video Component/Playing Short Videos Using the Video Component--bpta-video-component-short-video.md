---
title: "Playing Short Videos Using the Video Component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-video-component-short-video
fileName: bpta-video-component-short-video
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Video Playback Using the Video Component"
updated: "2026-11-23 13:49:13"
---
# Playing Short Videos Using the Video Component

#### Overview

Short videos are usually played on mobile smart devices and quickly spread through social or video platforms. This topic describes how to implement short video playback based on the [Video](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video) component in common scenarios of mainstream short video apps, including basic playback controls, orientation switching and rotation detection, smooth switching of short-form videos, video playback at a specified speed by long pressing the video, foreground/background state detection, volume control, and automatic continuous playback.

- Basic Playback Controls
- Orientation Switching and Rotation Detection
- Smooth Switching of Short-Form Videos
- Video Playback at a Specified Speed by Long Pressing the Video
- Foreground/Background State Detection
- Volume Control
- Automatic Continuous Playback

#### Basic Playback Controls

#### When to Use

The **Video** component is used to implement basic video playback controls, including playing and pausing a video. The implementation demo is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/F-pDKC5bSh2DT4mIBLsnWQ/en-us_image_0000002795405278.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=C793AF6D7FF40EA157340882E17D26B11614BF711FE78C0E365B55FE5B8B9E7D)

#### How to Implement

For details about the implementation principles, see the [implementation principles](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-video-component-long-video#section1669421012353) of basic playback controls in "Playing Long Videos Using the Video Component."

#### How to Develop

For details about the development procedure, see the [development procedure](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-video-component-long-video#section18477202813352) of basic playback controls in *Playing Long Videos Using the Video Component*.

#### Orientation Switching and Rotation Detection

#### When to Use

When a user needs to play a video in full-screen mode, the user can tap the full-screen button or rotate the device to switch between landscape and portrait modes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/vvUQMeiwRMSFhYv-xp8avw/en-us_image_0000002795405280.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=163DCB1D35E9E7852D27D980F35799E6B4440490FB7DA79594EB08EAB91AA802)

#### How to Implement

- Auto-rotation: Set the orientation field in the module.json5 configuration file. Set the automatic rotation orientation type to AUTO_ROTATION_RESTRICTED. The app will then automatically rotate with the sensor.
  You need to open the control center of the device in advance and disable the rotation lock. Otherwise, automatic rotation will not take effect.
- Manual rotation: Use setPreferredOrientation() to set the orientation of the main window.
  - USER_ROTATION_LANDSCAPE: rotates to landscape mode.
  - USER_ROTATION_PORTRAIT: rotates to portrait mode.

#### How to Develop

For details about the development procedure, see the [development procedure](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-video-component-long-video#section3703101910168) for orientation switching and rotation detection in *Playing Short Videos Using the Video Component*.

#### Smooth Switching of Short-Form Videos

#### When to Use

When a user swipes up or down, the video can quickly switch to the next or previous video, and the loading and playback are smooth without frame freezing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/883uyoUZR4-0Ux2zqX46KA/en-us_image_0000002795565218.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3A29882C1634D0723EF13F6E18DA32FC0A0A330B53F47B1A37235828226721D)

#### How to Implement

Set the [cachedCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#cachedcount15) attribute of the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component to specify the number of child components to be preloaded. Preload and cache the next video in advance to ensure smooth swiping without frame freezing and improve the smoothness of short video switching.

#### How to Develop

1. Set cachedCount of the Swiper component to 1 to preload the current, previous, and next videos.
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
2. Synchronously update currentIndex of the current video when swiping to switch videos. For details, see steps 2, 3, and 4 in the development procedure for automatic continuous playback.

#### Video Playback at a Specified Speed by Long Pressing the Video

#### When to Use

Users can long press the screen to play a video at 2x speed. As shown in the following figure, when a user long presses the screen, the message "2.0X fast-forwarding" is displayed and the video is played at 2x speed. When the user lift the finger, the video is played at the default speed of 1x.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/KJMlz4zxTymwyTaep1qj1Q/en-us_image_0000002824005255.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E5FDAC1B6898887B6486889A35BBF25C4DDB1E910B60A92F3CCCF4C9837378A)

#### How to Implement

Bind the [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture) event. When a user long presses the video edge, the video playback speed **currentProgressRate** in [VideoOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#videooptions) is dynamically set to implement the video playback at a specified speed.

#### How to Develop

1. Bind the LongPressGesture event. In the onAction() method, set the video playback speed to 2x, that is, PlaybackSpeed.Speed_Forward_2_00_X. In the onActionEnd() method, restore the initial playback speed to PlaybackSpeed.Speed_Forward_1_00_X. For details about the video playback speed options, see PlaybackSpeed.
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
2. Synchronously update the currentProgressRate parameter of the Video component to set the playback speed.
  ```
  Video({
    src: this.videoInfoList[this.activeIndex].uri,
    controller: this.controller,
    currentProgressRate: this.curRate
  })
  ```

#### Foreground/Background State Detection

#### When to Use

Enable the video to resume playback from the original position when an app switches from the foreground to the background and then returns to the foreground.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/w3rCFNjMQ1udv8vgfBFqzA/en-us_image_0000002795565220.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C52460C729047F0A2F211F1A0E476BC308C68D8B6E5277B7A07351CFEE742CF)

#### How to Implement

Use the [onForeground()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-lifecycle#onforeground) and [onBackground()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-lifecycle#onbackground) lifecycle methods to listen for the foreground/background state changes of the app and play or pause the video based on the state changes.

- When the app switches from the foreground to the background, call the pause() method of VideoController to pause the video.
- When the app returns to the foreground, call the start() method of VideoController to resume video playback.

#### How to Develop

1. In the EntryAbility.ets file, use setOrCreate() to set and cache the app's foreground and background states (using isForeGround):
  - When the app is running in the foreground, the value of isForeGround is true.
  - When the app is running in the background, the value of isForeGround is false.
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
2. In the custom VideoPlayer component, add the @Watch decorator to the state variable isForeGround and use the callback function foregroundStatus to listen for state variable changes.
  ```
  @Watch('foregroundStatus') @StorageLink('isForeGround') isForeGround: boolean = false;
  ```
3. In the callback function foregroundStatus, call the play/pause method of the Video component to pause the video when the app switches to the background and resume the video when the app returns to the foreground.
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

#### Volume Control

#### When to Use

Volume control is a common function in video apps. It allows users to adjust the volume by long pressing the screen and swiping up or down without leaving the video playback screen, thereby enhancing the viewing experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/UC65zSioRzy45W_XmgTHGg/en-us_image_0000002824005257.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=995BA735D04E0343B42021413EBE61EAA066C81FE3BDBF5D623DFE72C470F3E1)

#### How to Implement

The system volume panel [@ohos.multimedia.avVolumePanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel) provides the functions of displaying and adjusting the system volume. Based on the [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture) and [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) events, the swiping direction is set to the vertical direction. After long pressing the screen, users can swipe up to increase the volume and swipe down to decrease the volume to control the system volume.

#### How to Develop

1. Create the system volume panel AVVolumePanel.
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
2. Bind the Sequence gesture consisting of LongPressGesture and PanGesture.
  - When the LongPressGesture is triggered by a long press, the AVVolumePanel component is displayed.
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
  - When PanGesture is triggered by swiping after a long press, calculate and update the volume based on the swiping distance.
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

#### Automatic Continuous Playback

#### When to Use

After the current video ends, the player automatically loads and plays the next video without requiring any manual intervention.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/H0u98JfeS8yVRdjS4sAyIA/en-us_image_0000002824005251.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=351C42709268CAD54EB8D0F1694C843B39CF9201F41ABDCEDF7DB5E363C3CE87)

#### How to Implement

1. When the video playback ends, the onFinish() event is triggered, and the showNext() method of the Swiper component is called to switch to the next video.
2. Update the video index value in the onAnimationStart() callback function of the Swiper component.
3. Listen for changes in the video index value, and use the reset() and start() methods to reset and play the video, respectively.

#### How to Develop

1. In the onFinish() event of the Video component, call the showNext() method of the Swiper component.
  ```
  .onFinish(() => {
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'onFinish and showNext.');
    this.swiperController?.showNext();
  })
  ```
2. In the onAnimationStart() callback of the Swiper component, update currentIndex of the video.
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
3. In the custom VideoPlayer component, add the @Watch decorator to the state variable activeIndex and use the callback function activeIndexChange to listen for changes in the index of the current video.
  ```
  @Prop @Watch('activeIndexChange') activeIndex: number = 0; // Index of the currently playing video
  ```
4. In the callback function activeIndexChange, reset the playback progress to 0, and then call the reset() and start() methods of the Video component in sequence to reset and play the next video.
  ```
  // Monitor the change of activeIndex when the onchange event occurs.
  activeIndexChange() {
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'activeIndexChange.' + this.activeIndex);
    this.currentTime = 0; // Reset currentTime
    this.controller.reset(); // Reset VideoController
    this.controller.start(); // Start playing
  }
  ```

#### Sample Code

- Playing Short Videos Using the Video Component
