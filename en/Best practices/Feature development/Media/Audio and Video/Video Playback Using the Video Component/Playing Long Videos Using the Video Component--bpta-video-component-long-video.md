---
title: "Playing Long Videos Using the Video Component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-video-component-long-video
fileName: bpta-video-component-long-video
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Video Playback Using the Video Component"
updated: "2026-11-23 13:49:07"
---
# Playing Long Videos Using the Video Component

#### Overview

The **Video** component is used to play video files and control their playback states. This guide is designed for developers working on video playback apps. It addresses typical use cases in popular video playback apps and demonstrates how to use the **Video** component to implement long video playback. You will learn how to add essential features like basic playback controls, first frame display, full-screen playback, seeking to the playback position, small-window playback in the foreground, playback speed adjustment via button selection or the long-press gesture, loop playback, volume setting, and access to the media controller.

Before reading this guide, you are advised to learn about the [Video Playback (Video)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-video-player) component, [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component, [basic gestures](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/basic-gestures), and [AVSession Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-kit).

This topic describes how to implement the following scenarios:

- Basic Playback Controls
- First Frame Display
- Orientation Switching and Rotation Detection
- Seek Playback
- Playing Videos in a Small Window on the Foreground
- Playback Speed Adjustment Based on Button Clicks
- Setting the Playback Speed by Long Press
- Loop Playback
- Volume Control
- Integration with the Media Controller

#### Basic Playback Controls

#### When to Use

Use the **Video** component to implement basic video playback controls such as video playing and pausing. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/ofrYJujVRk2TBTjPxD1-Gw/en-us_image_0000002824004877.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2E97AF0397A380027EBF65E851C312F13EEE53363A7271FB42AEE6968684A0F)

#### How to Implement

Use the [VideoController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#videocontroller) object of the **Video** component to control video playback. **VideoController** calls methods such as [start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#start) and [pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#pause) at the bottom layer to switch the video playback status.

The following figure shows the relationship between the APIs and status changes of the **Video** component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/mT2FNjZcSWGDqLUHgT_Ylg/en-us_image_0000002823964897.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B3ADE2DB837D847CD458AE791B3A1F4901ACF15E3D4D33EDDA95BD989D17CBF)

#### How to Develop

1. Create a Video component.
2. Load video resources: Set the src parameter of Video and configure the data source of the video.
3. Prepare the video: Use the onPrepared() event to monitor the completion of video loading.
4. Create a video controller.
5. Play the video: Call the start() method of VideoController to play the video.
6. Pause playback: Call the pause() method of VideoController to pause video playback.

For details about how to use the **Video** component and **VideoController**, see [Video Playback (Video)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-video-player).

#### First Frame Display

#### When to Use

When a long video is not played, the first frame or a specific frame of the video is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/XhV2BqSoQI6ye2Rok2rZhg/en-us_image_0000002795564842.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED3FBC6BB7ED8CD4B33CA58ED1A033624B19ACB65EE7C0E25A4F630DE0051CC3)

#### How to Implement

To display the preview image when the video is not played, you can use either of the following methods to set the **Video** component:

- Solution 1: Use previewUri to set the preview image displayed when the video is not played. For details about the parameters, see VideoOptions.
  When the **previewUri** attribute is used to set the preview image, the system preferentially renders the image resource specified by **previewUri** before the video is played. The image is directly rendered to the display area of the **Video** component as the preview image, preventing a black or white screen before the playback starts.
- Solution 2: Use showFirstFrame to set the first frame displayed of the video. For details about the parameters, see PosterOptions.
  When the **showFirstFrame** attribute is set to **true** (the priority of **showFirstFrame** is higher than that of **previewUri**, and **previewUri** does not take effect in this case), the system asynchronously decodes the video file during player initialization and extracts the video frame data with the timestamp of 0 (first frame) as the first frame of the video.

| Solution | Advantage | Disadvantage | Application Scenario |
| --- | --- | --- | --- |
| previewUri | High flexibility. The image can be customized and does not depend on the first frame of the video.The first video frame is replaced with a static image to simplify decoding and reduce resource consumption for initialization.Existing image resources can be reused. | The preview image needs to be manually processed, and the code complexity is higher.The development and maintenance are more complex.Preview images need to be stored and loaded separately, requiring extra storage space. | This solution can be used to customize video covers, optimize online video preloading, or cache the first frame. |
| showFirstFrame | Easy to use. A Boolean value can be used to control whether to display the first frame of a video.Manual processing of code logic is not required.Only the first frame of the video is loaded and displayed, consuming less resources. | Low customizability. The first frame cannot be customized.If the first frame of a video is blank or black, user experience is affected.The first frame of an online video can be decoded and displayed only after the video is downloaded. | This solution is suitable for local videos that require high real-time performance of the first frame and simplified code logic. |

#### How to Develop

In the following example, **showFirstFrame** is used to set the first frame of a video to be displayed when the video is not played.

```
Video({
  src: this.videoSrc,
  controller: this.videoController,
  currentProgressRate: this.curRate, // Set playback speed.
  posterOptions: {
    showFirstFrame: true,
  }
})
```

For details about how to use **previewUri**, see [Example 1: Implementing Basic Video Playback Features](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#example-1-implementing-basic-video-playback-features).

#### Orientation Switching and Rotation Detection

#### When to Use

During video playback, users can tap the full-screen icon to play the video in full-screen mode or rotate the device to switch between landscape and portrait modes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/b_urTlqXT1iIiot8_2Ftng/en-us_image_0000002824004883.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=88146B5BFB6896673789AB5429AC2109229760A0EC059920AFC1EC14F1E8D7ED)

#### How to Implement

- Automatic rotation: If the rotation lock is disabled on the device control panel and orientation is set to AUTO_ROTATION_RESTRICTED, the app will automatically rotate with the sensor.
  You need to open the control center of the device in advance and disable the rotation lock. Otherwise, automatic rotation will not take effect.
- Manual rotation: Use setPreferredOrientation() to set the orientation of the main window.
  - USER_ROTATION_LANDSCAPE: rotates to landscape mode.
  - USER_ROTATION_PORTRAIT: rotates to portrait mode.

#### How to Develop

Implement automatic rotation using sensors.

1. Set Orientation to AUTO_ROTATION_RESTRICTED in the module.json5 file.
  ```
  "orientation": "auto_rotation_restricted",
  ```

Switch manually.

1. Use the setPreferredOrientation() method to set the orientation of the main window.
  ```
  public setMainWindowOrientation(orientation: window.Orientation) {
    if (!this.mainWindowClass) {
      return;
    }
    this.mainWindowClass.setPreferredOrientation(orientation)
      .then(() => {
        Logger.info('setPreferredOrientation succeed.');
      })
      .catch((err: BusinessError) => {
        Logger.error(TAG, `setPreferredOrientation failed. code: ${err.code}, message: ${err.message}`);
      })
  }
  ```
2. Use the setWindowSystemBarEnable() method to set the visibility mode of the status bar and bottom navigation bar in the main window.
  ```
  // Display the status bar of the main window and the bottom navigation.
  public enableWindowSystemBar(): void {
    if (!this.mainWindowClass) {
      return;
    }
    this.mainWindowClass.setWindowSystemBarEnable(['status', 'navigation'])
      .catch((err: BusinessError) => {
        Logger.error(TAG, `setWindowSystemBarEnable failed. code: ${err.code}, message: ${err.message}`);
      })
  }
  ```
  ```
  // Disable the status bar and bottom navigation of the main window.
  public disableWindowSystemBar(): void {
    if (!this.mainWindowClass) {
      return;
    }
    this.mainWindowClass.setWindowSystemBarEnable([])
      .catch((err: BusinessError) => {
        Logger.error(TAG, `setWindowSystemBarEnable failed. code: ${err.code}, message: ${err.message}`);
      })
  }
  ```
3. Click the full-screen button, set window.Orientation to USER_ROTATION_LANDSCAPE, and set the status bar and bottom navigation bar to be invisible.
  ```
  this.windowUtil.disableWindowSystemBar();
  this.windowUtil.setMainWindowOrientation(window.Orientation.USER_ROTATION_LANDSCAPE);
  ```
4. Click the zoom button, set window.Orientation to USER_ROTATION_PORTRAIT, and set the status bar and bottom navigation bar to be visible.
  ```
  this.windowUtil.enableWindowSystemBar();
  this.windowUtil.setMainWindowOrientation(window.Orientation.USER_ROTATION_PORTRAIT);
  ```

#### Seek Playback

#### When to Use

Tap or drag the custom progress bar to seek to a specific timestamp.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/iLtYcii-SCuPak4z-C5WCA/en-us_image_0000002824004873.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=F587EA3782974FD6C820725CF5D2DE5C5BEA6EB7146304482F361BC515690853)

#### How to Implement

The control bar of the **Video** component is controlled by the [controls](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#controls) attribute. When the **controls** attribute is set to **false**, the control bar is hidden. In this case, you use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to customize the playback progress bar and use the [setCurrentTime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#setcurrenttime8) method to specify the video playback progress to implement seek playback.

#### How to Develop

1. Set controls to false to disable the control bar of the Video component.
  ```
  Video({
    src: this.videoSrc,
    controller: this.videoController,
    currentProgressRate: this.curRate, // Set playback speed.
    posterOptions: {
      showFirstFrame: true,
    }
  })
  // ...
    .controls(false)
  ```
2. In the onChange() event of the Slider component, call the setCurrentTime() method of VideoController to pass the progress value of the Slider component, and set SeekMode to Accurate (by referring to SeekMode) to implement video seeking and play.
  ```
  Slider({
    value: this.currentTime,
    max: this.durationTime,
    step: 1
  })
    // ...
    .onChange((value) => {
      this.videoController.setCurrentTime(value, SeekMode.Accurate);
    })
  ```

#### Playing Videos in a Small Window on the Foreground

#### When to Use

When a user swipes down the video list during video playback, the **Video** component disappears from the page, and the video is played in a small window. In this way, the user can perform other operations, improving user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/LYZmpiuBTHKzNedgeznsiQ/en-us_image_0000002795564850.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=A54A7053009C8CA84D8E45FB56D782A64C8B64E39F0594F530BE5564D71701DC)

#### How to Implement

A custom component is used to play videos in a small window. The [onWillScroll()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#onwillscroll12) method is used to calculate the vertical offset of the **Scroll** component. When the offset exceeds the height of the **Video** component, the custom component is used to play videos in a small window.

The **Video** component does not support video playback in picture-in-picture (PiP) mode. For details about how to use the PiP mode, see the [PiP Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-long-video#pip-playback) section in the guide on long-form video playback with AVPlayer.

#### How to Develop

1. Customize the SmallWindowVideo component to play videos in a small window.
  ```
  @Component
  export struct SmallWindowVideo {
    // ...
  
    build() {
      Column() {
        Video({
          src: this.videoSrc,
          controller: this.videoController,
          currentProgressRate: this.curRate, // Set playback speed.
          posterOptions: {
            showFirstFrame: true,
          }
        })
          // ...
          .onPrepared((event) => {
            this.videoController.start();
            if (event) {
              this.videoController.setCurrentTime(this.currentTime, SeekMode.Accurate);
            }
          })
          .onUpdate((event) => {
            if (event) {
              this.currentTime = event.time;
            }
          })
        Image($r('app.media.video_close'))
          // ...
      }
      // ...
    }
  }
  ```
2. In the onWillScroll() event of the Scroll component, calculate the offset and determine whether to display the small window based on the offset.
  ```
  Scroll() {
    // ...
  }
  // ...
  .onWillScroll((_xOffset: number, yOffset: number) => {
    this.scrollVal += yOffset;
  })
  ```
  ```
  // Play in a small window.
  if (this.scrollVal >= 240 && this.isPlaying && !this.isFullScreen) {
    SmallWindowVideo({
      videoSrc: this.videoSrc,
      curRate: this.curRate,
      isMute: this.isMute,
      currentTime: this.currentTime,
      isPlaying: this.isPlaying,
      videoController: this.videoController,
    })
  }
  ```

#### Playback Speed Adjustment Based on Button Clicks

#### When to Use

When a video is played in landscape mode, users can tap a button to select a preset playback speed for the video, for example, 1.0, 1.25, 1.75, or 2.0.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/5aIBGSiVSsa9kUWt_xFC3w/en-us_image_0000002795404900.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=78EF15DAF59C87097A2E15C424CDD8C65FF0B2B48CA71280E8303AD33BABB458)

#### How to Implement

The **Video** component allows you to set the video playback speed using the **currentProgressRate** parameter. For details, see [VideoOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#videooptions). In addition, the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) component is combined to preset the video playback speed, so that the video can be played at the preset speed by clicking the speed button.

#### How to Develop

1. In the Menu component, preset the video playback speed and change the playback speed in the click event.
  ```
  @State curRate: PlaybackSpeed = PlaybackSpeed.Speed_Forward_1_00_X; // Playback speed.
  ```
  ```
  // Playback speed setting.
  @Builder
  SpeedMenu() {
    Menu() {
      MenuItem({ content: '2.0X' })
        .width('100%')
        .onClick(() => {
          this.playbackSpeed = '2.0X';
          this.curRate = PlaybackSpeed.Speed_Forward_2_00_X;
        })
      MenuItem({ content: '1.75X' })
        .width('100%')
        .onClick(() => {
          this.playbackSpeed = '1.75X';
          this.curRate = PlaybackSpeed.Speed_Forward_1_75_X;
        })
      MenuItem({ content: '1.25X' })
        .width('100%')
        .onClick(() => {
          this.playbackSpeed = '1.25X';
          this.curRate = PlaybackSpeed.Speed_Forward_1_25_X;
        })
      MenuItem({ content: '1.0X' })
        .width('100%')
        .onClick(() => {
          this.playbackSpeed = '1.0X';
          this.curRate = PlaybackSpeed.Speed_Forward_1_00_X;
        })
    }
    // ...
  }
  ```
2. Set the currentProgressRate parameter to the preset playback speed for the Video component.
  ```
  Video({
    src: this.videoSrc,
    controller: this.videoController,
    currentProgressRate: this.curRate, // Set playback speed.
    posterOptions: {
      showFirstFrame: true,
    }
  })
  ```

#### Setting the Playback Speed by Long Press

#### When to Use

When a video is played in landscape mode, a user can long press the screen to play the video at 2x speed. When the user releases the screen, the video resumes the default 1x playback speed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/etgqC2RARhy8galL4RKMYw/en-us_image_0000002795564844.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED4B81BF7F4D800DDDDCA9724C1B3808C9C38C5235D6039AE07B88BCDFFE1AAD)

#### How to Implement

Bind [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture) to set the playback speed by long pressing the screen edge.

#### How to Develop

1. Bind the LongPressGesture event, use the onAction() method to set the preset playback speed, and use the onActionEnd() method to restore the initial playback speed.
  ```
  LongPressGesture({ repeat: true })
    .onAction(() => {
      this.playbackSpeed = '2.0X';
      this.curRate = PlaybackSpeed.Speed_Forward_2_00_X;
    })
    .onActionEnd(() => {
      this.playbackSpeed = '1.0X';
      this.curRate = PlaybackSpeed.Speed_Forward_1_00_X;
    })
  ```
2. Configure the currentProgressRate parameter for the Video component and assign a new value to it.
  ```
  Video({
    src: this.videoSrc,
    controller: this.videoController,
    currentProgressRate: this.curRate, // Set playback speed.
    posterOptions: {
      showFirstFrame: true,
    }
  })
  ```

#### Loop Playback

#### When to Use

A video is replayed from the start upon completion to achieve seamless loop playback.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/Vn0T3TonSK2vibew51UAcw/en-us_image_0000002823964895.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7832556107F05A1E33B1CEE1A50E3A5D1E0F4A492408E02054F984201A95540)

#### How to Implement

Use the [loop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#loop) attribute of the **Video** component to implement loop playback for a single video. When the video playback ends, the system automatically triggers the **onFinish()** callback. In the callback, the player uses **setCurrentTime(0)** to reset the progress to the start position and calls **start()** to replay the video. This process is controlled by **VideoController** and does not require manual intervention.

#### How to Develop

Set the **loop** attribute of the **Video** component to **true** to implement seamless loop playback of a video.

```
Video({
  src: this.videoSrc,
  controller: this.videoController,
  currentProgressRate: this.curRate, // Set playback speed.
  posterOptions: {
    showFirstFrame: true,
  }
})
// ...
  .loop(true)
```

#### Volume Control

#### When to Use

Swiping to adjust the volume is a common interaction in video apps. Users can quickly adjust the volume by swiping up or down on the left side of the playback screen without interrupting the playback, improving user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/9-nFwx7WTBOkqfv44AExQQ/en-us_image_0000002795404904.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=6650CC0529CB39949FCA2301499135371D22685458EA2066336CE5192FD1760E)

#### How to Implement

The **AVVolumePanel** can be used to display and adjust the system volume. It is combined with the [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) event to set the sliding direction to vertical. Swipe up to increase the volume and down to decrease. For details, see [@ohos.multimedia.avVolumePanel (Volume Panel)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel).

#### How to Develop

1. Create the AVVolumePanel to display the system volume panel.
  ```
  AVVolumePanel({
    volumeLevel: this.volume,
    volumeParameter: {
      position: {
        x: 150,
        y: 300
      }
    }
  })
  ```
2. Bind the PanGesture gesture event to the component. Calculate and set the volume based on the slide distance.
  ```
  // Bind the swipe gesture event.
  PanGesture({ direction: PanDirection.Vertical })
    .onActionStart(() => {
    })
    .onActionUpdate((event: GestureEvent) => {
      this.visible = false;
      // Current Volume value = Volume value - Vertical offset (physical pixels) of the gesture / Screen height.
      let curVolume = this.volume - this.getUIContext().vp2px(event.offsetY) / this.screenHeight;
      // Limit the volume range between 0 and 15.
      curVolume = this.getValidValue(curVolume, CommonConstants.MIN_VOLUME, CommonConstants.MAX_VOLUME);
      if(curVolume === 0) {
        this.isMute = true;
      } else {
        this.isMute = false;
      }
      this.volume = curVolume;
    })
    .onActionEnd(() => {
      setTimeout(() => {
        this.visible = false;
      }, 1500)
    }),
  ```

#### Integration with the Media Controller

#### When to Use

When the **Video** component plays a video, the control center can be used to implement functions such as playing, pausing, switching, and seeking of the video, as well as starting an app by tapping.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/cmlJrn0VT_a_V0Tahar5-g/en-us_image_0000002795564852.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9E97E343356BB3E70881C05645274EE4ABA331A9FCE03CFF9025351F37E4497)

#### How to Implement

AVSession Kit enables apps to access the media controller. AVSession Kit is a system-provided service for managing audio and video playback, helping you quickly build unified display and control capabilities for audio and video.

#### How to Develop

1. Call avSession.createAVSession() to create an AVSession instance and set AVSessionType to video. After the session is created, call activate() to activate the session.
  ```
  public initAVSession() {
    if (!this.context) {
      return;
    }
    // Create a session object of video type.
    avSession.createAVSession(this.context, 'LONG_VIDEO_SESSION', 'video')
      .then((data: avSession.AVSession) => {
        this.avSession = data;
        this.setLaunchAbility();
        BackgroundTaskManager.startContinuousTask(this.context);
        // Activate session.
        this.avSession.activate()
          .then(() => {
            Logger.info(TAG, `AVSession activate successed`);
          })
          .catch((err: BusinessError) => {
            BackgroundTaskManager.stopContinuousTask(this.context);
            Logger.error(TAG, `AVSession activate failed. code: ${err.code}, message: ${err.message}`);
          })
      })
      .catch((err: BusinessError) => {
        Logger.error(TAG, `Create AVSession failed. code: ${err.code}, message: ${err.message}`);
      })
  }
  ```
2. Call setAVMetadata() to set metadata to be displayed in the media controller, such as assetId, title, and duration.
  ```
  public setAVMetadata(curSource: VideoInfo, duration: number) {
    if (!curSource) {
      return;
    }
    try {
      // Set session metadata.
      let metadata: avSession.AVMetadata = {
        assetId: `${curSource.index}`, // Media ID
        title: this.context?.resourceManager.getStringSync(curSource.name.id), // Title
        duration: duration // Media duration
      }
      if (this.avSession) {
        this.avSession.setAVMetadata(metadata)
          .catch((err: BusinessError) => {
            Logger.error(TAG, `Set AVMetadata failed. code: ${err.code}, message: ${err.message}`);
          })
      }
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `getStringSync failed. code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
3. Use setAVPlaybackState() to set the session playback state.
  ```
  // Set session playback status.
  public setAVSessionPlayState(playbackState: avSession.AVPlaybackState) {
    if (!this.avSession) {
      return;
    }
    this.avSession.setAVPlaybackState(playbackState, (err: BusinessError) => {
      if (err) {
        Logger.error(TAG, `SetAVPlaybackState failed. code: ${err.code}, message: ${err.message}`);
      } else {
        Logger.info('SetAVPlaybackState successfully');
      }
    })
  }
  ```
4. Call wantAgent.getWantAgent() to create a WantAgent and call setLaunchAbility() to set the UIAbility to be started by the media controller.
  ```
  public setLaunchAbility() {
    if (!this.context) {
      return;
    }
    const wantAgentInfo: wantAgent.WantAgentInfo = {
      wants: [
        {
          bundleName: this.context.abilityInfo.bundleName,
          abilityName: this.context.abilityInfo.name
        }
      ],
      actionType: wantAgent.OperationType.START_ABILITIES, // Enable multiple Abilities with pages.
      requestCode: 0,
      actionFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
    };
    // Create WantAgent
    wantAgent.getWantAgent(wantAgentInfo)
      .then((agent: WantAgent) => {
        if (this.avSession) {
          // Set up a WantAgent to initiate the Ability of the session.
          this.avSession.setLaunchAbility(agent)
            .catch((err: BusinessError) => {
              Logger.error(TAG, `SetLaunchAbility failed. code: ${err.code}, message: ${err.message}`);
            })
        }
      })
      .catch((err: BusinessError) => {
        Logger.error(TAG, `Get wantAgent failed. code: ${err.code}, message: ${err.message}`);
      })
  }
  ```
5. Register event listeners to respond to operations sent by the user from the media controller. The listeners include on('play'), on('pause'), on('playPrevious'), and on('playNext').
  ```
  // Set AVSession to listen.
  public async setAVSessionListener() {
    if (!this.avSessionController) {
      return;
    }
    try {
      this.avSessionController.getAVSession()?.on('play', () => this.sessionPlay());
      this.avSessionController.getAVSession()?.on('pause', () => this.sessionPause());
      this.avSessionController.getAVSession()?.on('seek', (msTime: number) => {
        this.sessionSeek(msTime);
      });
      this.avSessionController.getAVSession()?.on('setLoopMode', () => {
      });
      this.avSessionController.getAVSession()?.on('playPrevious', () => this.changePlayVideo(true));
      this.avSessionController.getAVSession()?.on('playNext', () => this.changePlayVideo(false));
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `Set AVSession listener failed. code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
6. Report the video playback state to the media controller. Call setAVPlaybackState() to report the video state information to the media controller for synchronization between the controller and app. The information includes the playback state, position, and duration.
  ```
  // Update AVSession playback status.
  updateIsPlay() {
    this.avSessionController.setAVSessionPlayState({
      state: this.isPlaying ? avSession.PlaybackState.PLAYBACK_STATE_PLAY :
        avSession.PlaybackState.PLAYBACK_STATE_PAUSE, // Playback status.
      position: {
        elapsedTime: this.currentTime * 1000, // Elapsed time.
        updateTime: new Date().getTime() // Update time.
      },
      duration: this.durationTime * 1000, // The duration of current media resources.
      speed: this.curRate
    })
  }
  ```

#### Sample Code

- Playing Long Videos Using the Video Component
