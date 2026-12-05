---
title: "Basic Playback Controls with AVPlayer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-avplayer-basic-control
fileName: bpta-avplayer-basic-control
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Video Playback Using AVPlayer"
updated: "2026-11-23 13:49:04"
---
# Basic Playback Controls with AVPlayer

#### Overview

This guide is designed for developers working on video playback apps. It addresses typical use cases in popular video playback apps and demonstrates how to use the **AVPlayer** system media player to create a video playback app.

This topic will walk you through using HarmonyOS media and ArkUI capabilities to implement essential playback features like play, pause, seek, mute, loop, window scaling, speed adjustment, and volume control. These features help create flexible interactions and optimal viewing experience.

Familiarize yourself with [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback) before proceeding.

#### Scenario Analysis

| Scenario | Description | Implementation |
| --- | --- | --- |
| [Basic Playback Controls](#section169581112135319) | Load video resources and control play, pause, and stop operations. | Use the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) APIs. |
| [Seek Playback](#section1897734041617) | Slide the progress bar to jump to a specific playback position. | Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement the progress bar, and trigger seek operations in the **onChange** callback. |
| [Muted Playback](#section15152110181715) | Toggle mute for media playback. | Call the [setMediaMuted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setmediamuted12) API of **AVPlayer**. |
| [Loop Playback](#section09619253174) | Automatically replay the video from the start upon completion. | Set the [loop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#properties) property to **true** for **AVPlayer** when it is in the prepared state. |
| [Window Scaling Mode Setting](#section18974144910175) | Adjust how video content fits the display area. | Adjust the [videoScaleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#videoscaletype9) property of **AVPlayer**. |
| [Speed Adjustment](#section1333481316184) | Adjust the playback speed via [button selection](#section1333481316184) or the [long-press gesture](#section364983943913). | Call the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) API of **AVPlayer** to set the playback speed, with appropriate UI components (either the combination of a button and a dialog box or the [long-press gesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture)). |
| [Volume Control](#section74003157187) | Slide on the screen to adjust the volume. | Use the [AVVolumePanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel) component to display the volume panel, and bind [pan gesture listeners](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) to the component for volume adjustment. |
| [Subtitle Loading and Switching](#section627701016296) | Display subtitles below the video and switch languages as needed. | Use [addSubtitleFromFd()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#addsubtitlefromfd12) of **AVPlayer** to load external subtitle resources, register the callback function [on('subtitleUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onsubtitleupdate12) of **AVPlayer** to manage updates, and switch subtitle resources and reset playback with the [reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9-1) API of **AVPlayer**. |

#### Basic Playback Controls

#### When to Use

Use [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback) to implement core video playback capabilities, including video resource loading, playing, pausing, stopping, and releasing.

#### How to Implement

This scenario demonstrates how to use **AVPlayer** to develop video playback features, using the complete playback of a video as an example to achieve end-to-end playback of raw media resources.

The playback process includes creating an **AVPlayer** instance, setting playback resources and windows, setting playback parameters (volume, speed, and scaling mode), controlling playback (play, pause, seek, and stop), resetting the playback configuration, and releasing the instance. During app development, you can use the **state** property of **AVPlayer** to obtain its state or call **on('stateChange')** to listen for state changes. If the app performs an operation when **AVPlayer** is not in the given state, the system may throw an exception or generate other undefined behavior.

For details, see [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback).

#### How to Develop

1. Creating instance: Call **createAVPlayer()** to create an **AVPlayer** instance. **AVPlayer** is initialized and enters the idle state.
2. Setting video resources: Set the **url** or **fdSrc** property of the **AVPlayer** instance. **AVPlayer** enters the initialized state.
3. Preparing for playback: Call the **prepare()** API. **AVPlayer** enters the prepared state.
4. Playing: Call the **play()** API. **AVPlayer** enters the playing state.
5. Pausing: Call the **pause()** API. **AVPlayer** enters the paused state.
6. Stopping: Call the **stop()** API. **AVPlayer** enters the stopped state.
7. Destroying instance: Call the **release()** API to destroy the instance. **AVPlayer** enters the released state and exits the playback.

#### Seek Playback

#### When to Use

Enable users to jump to specific points in the video by interacting with a progress bar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/uVRv_UoiSwG1qYkj1g7AQQ/en-us_image_0000002795564218.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=71E900A909A38989FBF30837D4E59CC5413AFA3998E9DA79BFA8CF0467D4D861)

#### How to Implement

Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component and the [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) API of **AVPlayer** to implement seeking.

#### How to Develop

Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement a progress bar, and set the component attributes to customize the progress bar style. Call the [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) API of **AVPlayer** in the **onChange()** event for precise playback positioning.

```
/**
 * Progress slider
 */
Slider({
  value: this.currentTime,
  min: 0,
  max: this.durationTime,
  style: SliderStyle.OutSet
})
  .id('Slider')
  .blockColor(Color.White)
  .trackColor(Color.Gray)
  .selectedColor($r('app.color.slider_selected'))
  .showTips(false)
  .onChange((value: number, mode: SliderChangeMode) => {
    if (mode === SliderChangeMode.Begin) {
      this.isSwiping = true;
      this.avPlayerController.videoPause();
    }
    this.avPlayerController.videoSeek(value);
    this.currentTime = value;
    if (mode === SliderChangeMode.End) {
      this.isSwiping = false;
      this.flag = true;
      this.avPlayerController.videoPlay();
    }
  })
```

#### Muted Playback

#### When to Use

Enable or disable muted playback via a toggle on the screen button for enhanced media playback interactivity.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/Eg9Dqx42SAyY2aFEzOG0HA/en-us_image_0000002824004249.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0402B891D01816F91E340590196405E7092B20EF375CD7E967BEE96E9225786)

#### How to Implement

Use the [setMediaMuted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setmediamuted12) API of **AVPlayer** to control the mute state.

#### How to Develop

1. Add a [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component (displayed as an icon) to the bottom operation bar, and set the component attributes to customize the button style. Call the **videoMuted()** API encapsulated in the **AvPlayerController.ets** file in the **onClick()** event.
  ```
  /**
   * Video Muted Button
   */
  Button() {
    Image(this.isMuted ? $r('app.media.ic_video_speaker_slash') : $r('app.media.ic_video_speaker'))
      .width($r('app.float.size_30'))
      .height($r('app.float.size_30'))
  }
  .type(ButtonType.Normal)
  .width($r('app.float.size_30'))
  .height($r('app.float.size_30'))
  .borderRadius($r('app.float.size_20'))
  .backgroundColor('rgba(0, 0, 0, 0)')
  .margin({ left: $r('app.float.size_5') })
  .fontColor(Color.White)
  .onClick(() => {
    this.isMuted = !this.isMuted;
    this.avPlayerController.videoMuted(this.isMuted)
  })
  ```
2. Call the [setMediaMuted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setmediamuted12) API of **AVPlayer** in **videoMuted()** to mute or unmute the video. In the API, the first parameter [mediaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#mediatype8) specifies the media type, where **MEDIA_TYPE_AUD** indicates audio. The second parameter specifies whether to mute the media.
  ```
  /**
   * Video muted
   * @param isMuted
   * @returns
   */
  async videoMuted(isMuted: boolean): Promise<void> {
    if (this.avPlayer) {
      try {
        this.isMuted = isMuted;
        await this.avPlayer!.setMediaMuted(media.MediaType.MEDIA_TYPE_AUD, isMuted)
      } catch (err) {
        hilog.error(CommonConstants.LOG_DOMAIN, TAG,
          `videoMuted failed, code is ${err.code}, message is ${err.message}`);
      }
    }
  }
  ```

#### Loop Playback

#### When to Use

Automatically replay the video from the start upon completion.

#### How to Develop

To implement loop playback, set the

loop

property to

true

for

AVPlayer

when it is in the prepared state.

```
// Callback function for state machine changes
this.avPlayer.on('stateChange', async (state) => {
  if (!this.avPlayer) {
    return;
  }
  switch (state) {
    // ...
    case 'prepared': // This state machine is reported after the prepare interface is successfully invoked.
      this.isReady = true;
      this.avPlayer.loop = true
      // ...
      break;
    // ...
  }
});
```

#### Window Scaling Mode Setting

#### When to Use

Allow users to adjust how video content scales to fit different display areas. This feature is crucial in scenarios involving frequent window resizing, aspect ratio adaptation, full-screen/windowed mode switching, and multi-screen collaboration when the video width and height are not fixed.

You can tap a button to bring up a quick settings menu. If you select **Stretch to Window Size**, the video is stretched to fill the entire window, ideal for making the most of the available screen space when aspect ratio preservation is not critical. If you select **Scale to Window by Shortest Side**, the video is scaled based on the shortest side while maintaining the original aspect ratio, perfect for keeping the content's intended look without distortion.

**Figure 1**Stretching to window size 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/9CZc7OJgS0Of0gbgZpEwmA/en-us_image_0000002824004251.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E3FBBACC64CCFB6FECEE9C472E91AB077564759007C8F2D3B6CD05F636C6990)

**Figure 2**Scaling to window by shortest side 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/LiAa30oHQnWZ2FXqlSaw6w/en-us_image_0000002824004243.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDB43199426035E7819220D2DAB7FFB95464D8BF338A18B13173A64FCD1ACE7B)

#### How to Implement

Switch window scaling modes by adjusting the [videoScaleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#videoscaletype9) setting in **AVPlayer**. Note that **VIDEO_SCALE_TYPE_SCALED_ASPECT** (scaling to window by longest side) is available for atomic services since API version 20. For earlier versions, you can set a fixed size for the video to match the screen dimensions.

The **videoScaleType** setting of **AVPlayer** takes effect only when the **height** and **width** of the **XComponent** are not fixed.

#### How to Develop

1. Select **Stretch to Window Size** or **Scale to Window by Shortest Side**, and then call the corresponding **videoScaleFit()** or **videoScaleFitCrop()** API.
  ```
  List() {
    ForEach(this.scaleList, (item: Resource, index) => {
      ListItem() {
        Column() {
          Row() {
            Text(item)
            // ...
            Blank()
            Image(this.windowScaleSelect === index ? $r('app.media.ic_radio_selected') :
              $r('app.media.ic_radio'))
            // ...
          }
          // ...
        }
        .width('90%')
      }
      .width('100%')
      .height($r('app.float.size_48'))
      .onClick(() => {
        this.windowScaleSelect = index;
        switch (this.windowScaleSelect) {
          case ZERO:
            this.avPlayerController.videoScaleFit();
            break;
          case ONE:
            this.avPlayerController.videoScaleFitCrop();
            break;
          default:
            break;
        }
        this.controller.close();
      })
    })
  }
  ```
2. Set the [videoScaleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#videoscaletype9) property of **AVPlayer** in **videoScaleFit()** or **videoScaleFitCrop()**. **VIDEO_SCALE_TYPE_FIT** means to stretch the video to the window size, and **VIDEO_SCALE_TYPE_FIT_CROP** means to scale the video based on the shortest side to fill the window.
  ```
  /**
   * Set window scale mode
   */
  videoScaleFit(): void {
    if (this.avPlayer) {
      try {
        this.avPlayer.videoScaleType = media.VideoScaleType.VIDEO_SCALE_TYPE_FIT
      } catch (err) {
        hilog.error(CommonConstants.LOG_DOMAIN, TAG,
          `videoScaleType_0 failed, code is ${err.code}, message is ${err.message}`);
      }
    }
  }
  
  videoScaleFitCrop(): void {
    if (this.avPlayer) {
      try {
        this.avPlayer.videoScaleType = media.VideoScaleType.VIDEO_SCALE_TYPE_FIT_CROP
      } catch (err) {
        hilog.error(CommonConstants.LOG_DOMAIN, TAG,
          `videoScaleType_1 failed, code is ${err.code}, message is ${err.message}`);
      }
    }
  }
  ```

#### Playback Speed Adjustment Based on Button Clicks

#### When to Use

Allow users to select preset options via buttons for flexible control over the video playback speed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/58O3FTlMTny32kDr-ke21A/en-us_image_0000002795564214.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=998A720F742F28610F8ADFFF7802BB44460C0FCAF6A416A59CC2F9688B260BFE)

#### How to Implement

Call the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) API of **AVPlayer** to set the playback speed according to the option chosen.

#### How to Develop

1. Offer options like 1.0X, 1.25X, 1.75X, or 2.0X. After the selection, call the corresponding playback speed setter.
  ```
    ForEach(this.speedList, (item: Resource, index) => {
      ListItem() {
        Column() {
          Row() {
            Text(item)
            // ...
            Blank()
            Image(this.speedSelect === index ? $r('app.media.ic_radio_selected') :
            $r('app.media.ic_radio'))
            // ...
          }
          // ...
        }
        .width('90%')
      }
      .width('100%')
      .height($r('app.float.size_48'))
      .onClick(() => {
        this.speedSelect = index;
        switch (this.speedSelect) {
          case ZERO:
            this.avPlayerController.videoSpeed(media.PlaybackSpeed.SPEED_FORWARD_1_00_X);
            break;
          case ONE:
            this.avPlayerController.videoSpeed(media.PlaybackSpeed.SPEED_FORWARD_1_25_X);
            break;
          case TWO:
            this.avPlayerController.videoSpeed(media.PlaybackSpeed.SPEED_FORWARD_1_75_X);
            break;
          case THREE:
            this.avPlayerController.videoSpeed(media.PlaybackSpeed.SPEED_FORWARD_2_00_X);
            break;
          default:
            break;
        }
        this.controller.close();
      })
    }, (item: Resource, index) => index + '_' + JSON.stringify(item))
  }
  ```
2. Call the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) API of **AVPlayer** to set the playback speed.
  ```
  videoSpeed(speed: number): void {
    if (this.avPlayer) {
      try {
        this.avPlayer.setSpeed(speed);
      } catch (err) {
        hilog.error(CommonConstants.LOG_DOMAIN, TAG,
          `videoSpeed failed, code is ${err.code}, message is ${err.message}`);
      }
    }
  }
  ```

#### Playback Speed Adjustment Based on Long Press Gesture

#### When to Use

Enable playback at 2x speed with a long press and resume 1x speed when the press is released.

#### How to Implement

Bind the [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture) event to a component, and call the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) API of **AVPlayer**. Pass **media.[PlaybackSpeed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#playbackspeed8).SPEED_FORWARD_2_00_X** on press start for 2x speed, and pass **media.PlaybackSpeed.SPEED_FORWARD_1_00_X** on press end to revert to 1x speed.

#### How to Develop

1. Bind the [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture) event to a component, and call the **videoSpeed()** API. Pass **media.PlaybackSpeed.SPEED_FORWARD_2_00_X** on press start for 2x speed, and pass **media.PlaybackSpeed.SPEED_FORWARD_1_00_X** on press end to revert to 1x speed.
  ```
  .gesture(
    LongPressGesture({ repeat: true })
      .onAction(() => {
        this.speedSelect = CASE_THREE
        this.avPlayerController.videoSpeed(media.PlaybackSpeed.SPEED_FORWARD_2_00_X);
      })
      .onActionEnd(() => {
        this.speedSelect = CASE_ZERO
        this.avPlayerController.videoSpeed(media.PlaybackSpeed.SPEED_FORWARD_1_00_X);
      })
  )
  ```
2. Call the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) API of **AVPlayer** to set the playback speed.
  ```
  videoSpeed(speed: number): void {
    if (this.avPlayer) {
      try {
        this.avPlayer.setSpeed(speed);
      } catch (err) {
        hilog.error(CommonConstants.LOG_DOMAIN, TAG,
          `videoSpeed failed, code is ${err.code}, message is ${err.message}`);
      }
    }
  }
  ```

#### Volume Control

#### When to Use

Enable users to adjust volume through intuitive vertical swipe gestures without interrupting playback. Volume control is positioned on the left side of the window, and users can simply slide up or down to adjust the volume level.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/pmeQISJWT127H5i1tVh1kg/en-us_image_0000002795404272.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=21A2D3BE72534B83042FD320022967D6AFF30DB298D6F357FA36225B25277393)

#### How to Implement

Use the [AVVolumePanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel) component to display the system volume panel, bind the [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) event to the component, and set the sliding direction to vertical. Slide up to increase volume and down to decrease.

#### How to Develop

1. Add the [AVVolumePanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel) component to display the system volume panel.
  ```
  import { AVVolumePanel } from '@kit.AudioKit';
  
  @Component
  export struct SetVolume {
    @Prop volume: number = 5
    @Prop volumeVisible: boolean = false
  
    build() {
      Column() {
        AVVolumePanel({
          volumeLevel: this.volume,
          volumeParameter: {
            position: {
              x: 50,
              y: 1000
            }
          }
        })
          .width(10)
      }
      .visibility(this.volumeVisible ? Visibility.Visible : Visibility.Hidden)
      .height('50%')
    }
  }
  ```
2. Bind the [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) gesture event to the component and calculate the volume based on slide distance.
  ```
  .gesture(
    PanGesture({ direction: PanDirection.Vertical })
      .onActionStart(() => {
      })
      .onActionUpdate((event: GestureEvent) => {
        this.volumeVisible = true;
        let curVolume = this.volume - this.getUIContext().vp2px(event.offsetY) / this.windowHeight;
        curVolume = curVolume >= 15.0 ? 15.0 : curVolume;
        curVolume = curVolume <= 0.0 ? 0.0 : curVolume;
        this.volume = curVolume;
      })
      .onActionEnd(() => {
        this.setVolumeTimer();
      })
  )
  ```

#### Subtitle Loading and Switching

#### When to Use

Allow users to load external subtitle files and switch between different languages with proper synchronization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/YtL_PP0USO-1D09wPbaa0g/en-us_image_0000002823964263.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=346A4D863C1C2525335344BB71507D9FC4AB49D82AA7539ACDC857B85377A3A3)

#### How to Implement

Use the [addSubtitleFromFd()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#addsubtitlefromfd12) API of **AVPlayer** to load external subtitles, and use the [on('subtitleUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onsubtitleupdate12) API to register a subtitle callback. In the callback, fetch subtitle text and refresh the content displayed by the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component using the status variable. Use the **Text** component to display subtitles and set the font format.

To switch subtitle languages, load the corresponding subtitle resources for the selected language, and then call the [reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9-1) API of **AVPlayer** to reset **AVPlayer** and reinitialize it.

#### How to Develop

1. Use the [addSubtitleFromFd()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#addsubtitlefromfd12) API of **AVPlayer** to add an external subtitle resource to the video.
  ```
  if (this.curSource.caption) {
    let fileDescriptorSub = await this.context.resourceManager.getRawFd(this.curSource.caption);
    this.avPlayer.addSubtitleFromFd(fileDescriptorSub.fd, fileDescriptorSub.offset, fileDescriptorSub.length)
      .catch((err: BusinessError) => {
        hilog.error(CommonConstants.LOG_DOMAIN, TAG,
          `addSubtitleFromFd failed, code is ${err.code}, message is ${err.message}`);
      });
  }
  ```
2. Subscribe to external subtitle events using the [on('subtitleUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onsubtitleupdate12) API of **AVPlayer** to receive updates. An app can subscribe to only one subtitle update event. When the app initiates multiple subscriptions to this event, the last subscription is applied. In the callback, retrieve subtitle text and current time. In this way, the content displayed by the **Text** component can be refreshed through the status variable.
  ```
  this.avPlayer.on('subtitleUpdate', (info: media.SubtitleInfo) => {
    if (info) {
      let text = (!info.text) ? '' : info.text;
      this.currentCaption = text; //update current caption content
    } else {
      this.currentCaption = '';
      hilog.error(CommonConstants.LOG_DOMAIN, TAG, 'subtitleUpdate info is null');
    }
  });
  ```
3. Use the status variable to refresh the content displayed by the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component and adjust the subtitle's font format by modifying the component attributes.
  ```
  Stack({ alignContent: Alignment.Center }) {
    Text(this.avPlayerController.currentCaption)
      .fontColor(Color.White)
      .fontSize($r('app.float.size_20'))
      .fontFamily('Sans')
  }
  .width('100%')
  .position({ x: $r('app.float.size_zero'), y: $r('app.float.size_216') })
  .zIndex(1)
  ```
4. Switch the subtitle resource based on the selected language, and call the [reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9-1) API of **AVPlayer** to reset **AVPlayer** and reinitialize it.
  ```
  async languageChange(languageSelect: number = 0): Promise<void> {
    if (this.avPlayer) {
      try {
        if (this.curSource && this.curSource.caption) {
          this.curSource.caption = languageSelect === 0 ? 'captions.srt' : 'en_captions.srt'
          this.curSource.seekTime = this.avPlayer.currentTime;
          await this.avPlayer.reset();
          this.initAVPlayer(this.curSource, this.surfaceID, this.avPlayer);
        }
      } catch (err) {
        hilog.error(CommonConstants.LOG_DOMAIN, TAG,
          `languageChange failed, code is ${err.code}, message is ${err.message}`);
      }
    }
  }
  ```

#### Sample Code

- Basic Playback Controls with AVPlayer
