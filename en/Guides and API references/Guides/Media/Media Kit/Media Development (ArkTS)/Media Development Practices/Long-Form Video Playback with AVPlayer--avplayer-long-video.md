---
title: "Long-Form Video Playback with AVPlayer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-long-video
fileName: avplayer-long-video
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Media Development Practices"
updated: "2026-12-02 11:47:58"
---
# Long-Form Video Playback with AVPlayer

#### Overview

This guide is designed for developers working on video playback applications. It addresses typical use cases in popular video playback applications and demonstrates how to use AVPlayer, the system's media player, to implement long-form video playback. This document provides guidance for you to implement development scenarios such as brightness control, focus management, foreground/background perception, bullet comment sending and display, video screenshot, picture-in-picture (PiP) playback, background playback and access to the Media Controller, and first-frame display of videos.

For details about the basic playback control, precise seeking, muted playback, window zoom setting, playback speed adjustment, volume control, and subtitle mounting scenarios, see [Basic Playback Controls with AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-avplayer-basic-control).

This course describes the following:

- Brightness Control
- Focus Management
- Foreground/Background State Detection
- Bullet Comment Sending and Display
- Video Frame Capture
- PiP Playback
- Integrating with the Media Controller
- Background Playback
- First Frame Display
- Orientation Switching and Rotation Detection
- Seamless Video Transition

#### Brightness Control

#### Scenario

Enable users to adjust the screen brightness with a swipe gesture while they watch videos in landscape mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/_E9ikrN2SO6KdyQUjSuKJA/en-us_image_0000002828549977.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=79DF13973D88318C4BEDD0A4053040706C246959724253E4C16A1A26CF7B24D9)

#### How to Implement

Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to set the brightness panel and bind the [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) event to the component. When the pan gesture is moving, call [setWindowBrightness()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbrightness9) to increase or decrease brightness when swiping up or down, respectively.

#### How to Develop

1. In full-screen mode, place a **Slider** component on the right to display the brightness level.
  ```
  Column() {
    Stack() {
      Slider({
        value: this.screenBrightness,
        min: 0,
        max: 1,
        step: 0.05,
        style: SliderStyle.NONE,
        direction: Axis.Vertical,
        reverse: true
      })
        .visibility(this.visible ? Visibility.Visible : Visibility.Hidden)
        .height(160)
        .selectedColor(Color.White)
        .trackColor(Color.Black)
        .trackThickness(40)
        .onChange(async (value: number) => {
          this.screenBrightness = value;
          let windowStage: window.WindowStage = AppStorage.get(KeyConstants.KEY_WINDOW_STAGE) as window.WindowStage;
          try {
            let mainWin: window.Window = windowStage.getMainWindowSync();
            await mainWin.setWindowBrightness(value);
          } catch (exception) {
            Logger.error(TAG, `getMainWindowSync failed: code: ${exception.code}, message: ${exception.message}`);
          }
        })
  
      Image($r('app.media.sun_max_fill'))
        .visibility(this.visible ? Visibility.Visible : Visibility.Hidden)
        .margin({ top: 120 })
        .width(20)
        .height(20)
    }
    .margin({
      top: 0,
      right: 0
    })
  }
  .width('50%')
  .alignItems(HorizontalAlign.End)
  .justifyContent(FlexAlign.Center)
  .padding({
    right: 30,
    bottom: 20
  })
  ```
2. Bind a PanGesture event on the video playback screen. Set the event to be triggered only when a vertical pan gesture is detected within the right-side area of the screen. Upon triggering, it invokes the **setWindowBrightness()** API to adjust the brightness. Here, **setScreenBrightness()** is a wrapper of **setWindowBrightness()**.
  ```
  private processGesture(event: GestureEvent) {
    if (event.fingerList.length === 0) {
      return;
    }
    if (event.fingerList[0].globalX > (this.getUIContext().px2vp(this.screenWidth / 2))) {
      if (this.isInputtingBulletComment) {
        return;
      }
      this.visible = true;
      let curBrightness = this.screenBrightness - this.getUIContext().vp2px(event.offsetY) / this.screenHeight;
      curBrightness = this.getValidValue(curBrightness, 0.0, 1.0);
      this.screenBrightness = curBrightness;
      this.setScreenBrightness(this.screenBrightness);
    } else {
      this.visible = false;
      let curVolume = this.volume - this.getUIContext().vp2px(event.offsetY) / this.screenHeight;
      curVolume = this.getValidValue(curVolume, 0.0, 15.0);
      this.volume = curVolume;
    }
  }
  ```
  ```
  .gesture(
    PanGesture({ direction: PanDirection.Vertical })
      .onActionStart(() => {
      })
      .onActionUpdate((event: GestureEvent) => {
        this.processGesture(event);
      })
      .onActionEnd(() => {
        setTimeout(() => {
          this.visible = false;
        }, 3000)
      })
  )
  ```

#### Focus Management

#### Scenario

Manage audio focus during playback by correctly setting the audio stream type, managing interruption events, and customizing focus strategies.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/TPri8gGZRomLTA4wKilvbA/en-us_image_0000002828669905.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B177684BCC2F137D7E94993FB18A5FF4FC280FBFCFA8CD0D86DDE62D73518BF)

#### How to Implement

Use the [on('audioInterrupt')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onaudiointerrupt9) method of AVPlayer to listen for audio focus changes and perform corresponding processing based on the [interruption type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interruptforcetype9) and [interruption hint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interrupthint). For more information about focus management, see [Audio Focus Management](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management).

- INTERRUPT_FORCE: Triggered by events like alarms or incoming calls. This type causes playback to pause automatically.
- When the alarm clock or phone prompt tone ends, the system sends an interruption event. The interruption type is INTERRUPT_SHARE, and the interruption hint is INTERRUPT_HINT_RESUME. After detecting the event, the application should call the play() function of AVPlayer to resume playback.

#### How to Develop

1. Register [on('audioInterrupt')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onaudiointerrupt9) through the AVPlayer instance to listen for external interruption events. When the interruption type is **INTERRUPT_FORCE**, the video playback is automatically interrupted.
2. When the interruption type is **INTERRUPT_SHARE** and the hint is **INTERRUPT_HINT_RESUME**, call the **videoPlay()** API to resume video playback. Here, **videoPlay()** is a wrapper of [play()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#play9).
  ```
  private setInterruptCallback() {
    if (!this.avPlayer) {
      return;
    }
    this.avPlayer.on('audioInterrupt', async (interruptEvent: audio.InterruptEvent) => {
      if (interruptEvent.forceType === audio.InterruptForceType.INTERRUPT_FORCE) {
        switch (interruptEvent.hintType) {
          case audio.InterruptHint.INTERRUPT_HINT_PAUSE:
          case audio.InterruptHint.INTERRUPT_HINT_STOP:
            this.isPlaying = false;
            this.updateIsPlay();
            break;
          case audio.InterruptHint.INTERRUPT_HINT_DUCK:
          case audio.InterruptHint.INTERRUPT_HINT_UNDUCK:
            break;
          default:
            break;
        }
      } else if (interruptEvent.forceType === audio.InterruptForceType.INTERRUPT_SHARE) {
        switch (interruptEvent.hintType) {
          case audio.InterruptHint.INTERRUPT_HINT_RESUME:
            this.videoPlay();
            break;
          default:
            break;
        }
      }
    });
  }
  ```

#### Foreground/Background State Detection

#### Scenario

Enable the video to resume playback from the original position when an application moves from the foreground to the background and then returns to the foreground.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/g4b-UM6pRsSUdgH88nZF4A/en-us_image_0000002800270020.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=B13A8622C301C7219DF4F65D08365590210972825A92A0AFDBAAAB4CB4C93550)

#### How to Implement

Call the [play()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#play9) method of AVPlayer in the **onPageShow()** lifecycle method when the application is switched to the foreground, and call the [pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#pause9) method of AVPlayer in the **onPageHide()** lifecycle method when the application is switched to the background.

#### How to Develop

1. Change the status variable in **onPageShow()** and **onPageHide()** of the main page.
  ```
  onPageHide(): void {
    this.isPageShow = false;
  }
  ```
  ```
  onPageShow(): void {
    this.isPageShow = true;
  }
  ```
2. Add the **@Watch** decorator to the state variable in the video playback component.
  ```
  @Prop @Watch('onPageShowChange') isPageShow: boolean = false;
  ```
3. Listen for the **onPageShowChange** event and call the play/pause API of AVPlayer to pause the video when the application moves to the background and resume the video when it returns to the foreground. Here, **avPlayerController** is a controller instance that implements basic playback control based on the AVPlayer. **resumePlayback()** and **pausePlay()** are wrappers of [play()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#play9) and [pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#pause9), respectively.
  ```
  onPageShowChange() {
    if (!this.isPIPShow && this.curIndex === this.index) {
      this.isPageShow ? this.resumePlayback() : this.pausePlay();
    }
  }
  ```
  ```
  private resumePlayback() {
    if (!this.avPlayerController.isPlaying) {
      this.avPlayerController.videoPlay();
    }
  }
  ```
  ```
  private pausePlay() {
    if (this.avPlayerController.isPlaying) {
      this.avPlayerController.videoPause();
    }
  }
  ```

#### Bullet Comment Sending and Display

#### Scenario

Allow users to send real-time, on-screen comments during video playback or live streams, significantly enhancing user engagement and interactivity.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/DWMOrZOpSqOlix-6tRgF1Q/en-us_image_0000002800110084.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=76F72E46B4DD34B9ED624AB2E907D8103F3687D5F91B0B4F3B2BB8AC6F277D30)

#### How to Implement

Use an array to store and send bullet comments, and implement the horizontal movement animation of bullet comments based on the [setInterval()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-timer#setinterval) function and [translate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation#translate) attribute.

#### How to Develop

1. Define an empty array within the video playback component to store all active bullet comments. When a user submits a new comment, add the input content to this array.
  ```
  private sendBulletComment() {
    if (this.bulletCommentInput.trim()) {
      this.bulletComments = [...this.bulletComments, new BulletComment(this.bulletCommentInput, true)];
      this.bulletCommentInput = '';
      if (this.bulletComments.length > 50) {
        this.bulletComments = this.bulletComments.slice(1);
      }
    }
    this.resumePlayback();
  }
  ```
2. In the bullet comment display component, call [setInterval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-timer#setinterval) to set a timer. The timer periodically updates the [translate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation#translate) attribute of the **Text** component that carries the bullet comment content to update the positions of all bullet comments.
  ```
  private startAnimation() {
    if (this.timerId > 0) {
      clearInterval(this.timerId);
    }
    this.timerId = setInterval(() => {
      let needUpdate = false;
      this.bulletComments.forEach(item => {
        const positionX = item.translateX - item.speed;
        if (positionX !== item.translateX) {
          item.translateX = positionX;
          needUpdate = true;
        }
      });
      const beforeLength = this.bulletComments.length;
      this.bulletComments =
        this.bulletComments.filter(item => item.translateX > -20);
      if (needUpdate || this.bulletComments.length !== beforeLength) {
        this.forceUpdate = !this.forceUpdate;
      }
    }, 16);
  }
  ```

#### Video Frame Capture

#### Scenario

Enable users to capture frames during video playback and perform fine-tuning by navigating to adjacent frames, ensuring the captured image meets their expectations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/XPI785R_Tt23FIRgm-eBCg/en-us_image_0000002828549979.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=1653E06FCF7353CB0D09D0395788598FA1CA9F564CDF0EBC87C1A8F9BC24F747)

#### How to Implement

Use [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) as the media stream playback component and obtain the screenshot capability of the component through the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-uicontext-component-snapshot) object.

#### How to Develop

1. Call **getUIContext().getComponentSnapshot().get()** on the XComponent to capture a screenshot of the current frame.
  ```
  private async screenshot() {
    try {
      this.pixmap = await this.getUIContext().getComponentSnapshot().get(`videoXComponent_${this.curSource.index}`);
    } catch (exception) {
      Logger.error(TAG, `screenshot failed: code: ${exception.code}, message: ${exception.message}`);
    }
  }
  ```
2. Call [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) of AVPlayer to seek to the previous or next second of the video timeline. Repeat step 1 to capture a new screenshot from the current position. Note: **avPlayerController** is the controller instance implemented based on the AVPlayer for basic playback controls, and **videoSeek()** is a wrapper of **seek()**.
  ```
  private async clickPreviousFrame() {
    this.avPlayerController?.videoSeek(this.screenshotTime - 1000 / ScreenShotConstants.FRAME_RATE);
    this.pausePlay();
    if (this.previousFrameTimerId) {
      clearTimeout(this.previousFrameTimerId);
    }
    this.previousFrameTimerId = setTimeout(() => {
      this.screenshot()
    }, 500)
    this.screenshotTime -= 1000 / ScreenShotConstants.FRAME_RATE;
    this.screenshotTime = Math.max(0, Math.min(this.screenshotTime, this.avPlayerController.durationTime));
  }
  ```
  ```
  private async clickNextFrame() {
    this.avPlayerController?.videoSeek(this.screenshotTime + 1000 / ScreenShotConstants.FRAME_RATE);
    this.pausePlay();
    if (this.nextFrameTimerId) {
      clearTimeout(this.nextFrameTimerId);
    }
    this.nextFrameTimerId = setTimeout(() => {
      this.screenshot()
    }, 500)
    this.screenshotTime += 1000 / ScreenShotConstants.FRAME_RATE;
    this.screenshotTime = Math.max(0, Math.min(this.screenshotTime, this.avPlayerController.durationTime));
  }
  ```

#### PiP Playback

#### Scenario

Allow users to display the video content in a small, floating window, while they can perform other operations on the screen, enhancing their overall experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/1Z-Y__QaToWg5KHdi3s-7w/en-us_image_0000002828669907.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=A265DE8C54488C9727133BBE6F581F5771E41D6D38B340965F109C468CCDD2E6)

#### How to Implement

Use [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) as the media stream playback component and implement basic PiP functions through the [PiPWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pipwindow#modules-to-import) module.

- Only the UI that uses the XComponent as the media stream playback component can enter PiP mode. The type of the XComponent must be set to surface or XComponentType.SURFACE.
- In versions earlier than API version 20, PiP functionality using the XComponent is supported on phones and tablets. Starting from API version 20, support extends to phones, PCs/2-in-1 devices, and tablets.

#### How to Develop

1. Create a PiP controller, and call [setAutoStartEnabled()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pipwindow#setautostartenabled)(true). This enables the automatic activation of PiP mode when the application is switched to the home screen.
  ```
  async createPipController() {
    if (!this.pipController) {
      try {
        this.pipController = await PiPWindow.create({
          context: this.context,
          componentController: this.xComponentController,
          templateType: PiPWindow.PiPTemplateType.VIDEO_PLAY
        });
      } catch (exception) {
        Logger.error(TAG,
          `pipController init failed, Code:${exception.code}, message:${exception.message}`);
      }
    }
    this.pipController?.on('stateChange', (state: PiPWindow.PiPState, reason: string) => {
      this.onStateChange(state, reason);
    });
  
    this.pipController?.on('controlPanelActionEvent', (event: PiPWindow.PiPActionEventType, status?: number) => {
      this.onActionEvent(event, status);
    });
    this.pipController?.setAutoStartEnabled(true);
  }
  ```
2. Register callbacks for the lifecycle and control events.
  ```
  onStateChange(state: PiPWindow.PiPState, reason: string) {
    switch (state) {
      case PiPWindow.PiPState.ABOUT_TO_START:
        this.curState = 'ABOUT_TO_START';
        break;
      case PiPWindow.PiPState.STARTED:
        this.curState = 'STARTED';
        let status: PiPWindow.PiPControlStatus =
          this.avPlayerController?.isPlaying ? PiPWindow.PiPControlStatus.PLAY : PiPWindow.PiPControlStatus.PAUSE;
        this.pipController?.updatePiPControlStatus(PiPWindow.PiPControlType.VIDEO_PLAY_PAUSE, status);
        break;
      case PiPWindow.PiPState.ABOUT_TO_STOP:
        this.curState = 'ABOUT_TO_STOP';
        break;
      case PiPWindow.PiPState.STOPPED:
        this.curState = 'STOPPED';
        break;
      case PiPWindow.PiPState.ABOUT_TO_RESTORE:
        this.curState = 'ABOUT_TO_RESTORE';
        break;
      case PiPWindow.PiPState.ERROR:
        this.curState = 'ERROR';
        break;
      default:
        break;
    }
  }
  ```
  ```
  onActionEvent(event: PiPWindow.PiPActionEventType, status?: number) {
    switch (event) {
      case 'playbackStateChanged':
        if (status === 0) {
          this.avPlayerController?.videoPause();
        } else if (status === 1) {
          this.avPlayerController?.videoPlay();
        }
        break;
      default:
        break;
    }
  }
  ```
3. Destroy the PiP controller, and call **setAutoStartEnabled()(false)** to disable the automatic activation of PiP mode.
  ```
  destroyPipController() {
    if (!this.pipController) {
      return;
    }
    this.pipController.setAutoStartEnabled(false);
    this.pipController.off('stateChange');
    this.pipController.off('controlPanelActionEvent');
    this.pipController = undefined;
  }
  ```

#### Integrating with the Media Controller

#### Scenario

The Media Controller is used to control the playback, pause, and switching between previous/next videos

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/sQ4vuYQzQ5efnbaxoLG7zA/en-us_image_0000002800270022.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=C914612015ACAE3EB3274FA2FACCAB71413A05D7DA3EAC92C358B290B8BF0259)

#### How to Implement

Use [AVSessionKit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-kit) to implement integration with the Media Controller for video applications.

#### How to Develop

1. Use [createAVSession()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-f#avsessioncreateavsession10) to create an AVSession instance and activate the session. Set [AVSessionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avsessiontype10) to **video**.
  ```
  public initAvSession() {
    this.context = AppStorage.get(KeyConstants.KEY_CONTEXT);
    if (!this.context) {
      Logger.error(TAG, 'session create failed : context is undefined');
      return;
    }
    avSession.createAVSession(this.context, 'LONG_VIDEO_SESSION', 'video').then(async (avSession) => {
      this.avSession = avSession;
      BackgroundTaskManager.startContinuousTask(this.context);
      this.setLaunchAbility();
      this.avSession.activate().catch((err: BusinessError) => {
        Logger.error(TAG, `avSession activate failed, code is ${err.code}, message is ${err.message}`);
      });
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `createAVSession failed, code is ${err.code}, message is ${err.message}`);
    });
  }
  ```
2. Call [setAVMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavmetadata10) to provide metadata information for display in the Media Controller. The metadata includes the media ID (**assetId**), title (**title**), image displayed (**mediaImage**), and media duration (**duration**).
  ```
  public async setAVMetadata(curSource: VideoData, duration: number) {
    if (curSource === undefined) {
      Logger.error(TAG, 'SetAVMetadata Error, curSource is null');
      return;
    }
    let metadata: avSession.AVMetadata = {
      assetId: `${curSource.index}`,
      title: curSource.name,
      duration: duration
    };
    if (this.avSession) {
      this.avSession.setAVMetadata(metadata).then(() => {
        this.avSessionMetadata = metadata;
      }).catch((err: BusinessError) => {
        Logger.error(TAG, `SetAVMetadata BusinessError: code: ${err.code}, message: ${err.message}`);
      });
    }
  }
  ```
3. Set the **UIAbility** to be launched by the media controller.
  ```
  private setLaunchAbility() {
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
      actionType: wantAgent.OperationType.START_ABILITIES,
      requestCode: 0,
      wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
    };
    wantAgent.getWantAgent(wantAgentInfo).then((agent) => {
      if (this.avSession) {
        this.avSession.setLaunchAbility(agent).catch((err: BusinessError) => {
          Logger.error(TAG, `setLaunchAbility failed: code: ${err.code}, message: ${err.message}`);
        });
      }
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `getWantAgent failed: code: ${err.code}, message: ${err.message}`);
    });
  }
  ```
4. Register a listener for playback control command events so that the application can respond to playback control commands delivered by the user through the Media Controller, such as [on('play')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onplay10), [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onpause10), [on('playPrevious')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onplayprevious10), and [on('playNext')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onplaynext10).
  ```
  public async setAvSessionListener() {
    if (!this.avSessionController) {
      return;
    }
    try {
      this.avSessionController.getAvSession()?.on('play', () => this.sessionPlayCallback());
      this.avSessionController.getAvSession()?.on('pause', () => this.sessionPauseCallback());
      this.avSessionController.getAvSession()?.on('seek', (seekTime: number) => this.sessionSeekCallback(seekTime));
      this.avSessionController.getAvSession()?.on('setLoopMode', (mode: avSession.LoopMode) => {
        Logger.info(`on setLoopMode: ${mode}`);
      });
      this.avSessionController.getAvSession()?.on('playPrevious', () => {
        this.sessionPlayPreviousCallback();
      });
      this.avSessionController.getAvSession()?.on('playNext', () => {
        this.sessionPlayNextCallback();
      });
    } catch (exception) {
      Logger.error(TAG,
        `Invoke setAvSessionListener failed, code is ${exception.code}, message is ${exception.message}`);
    }
  }
  ```
5. Call [setAVPlaybackState()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavplaybackstate10) to report the video state information to the Media Controller for synchronization between the Media Controller and application. The information includes the playback state, position, and duration.
  ```
  private updateIsPlay() {
    this.avSessionController.setAvSessionPlayState({
      state: this.isPlaying ? avSession.PlaybackState.PLAYBACK_STATE_PLAY :
        avSession.PlaybackState.PLAYBACK_STATE_PAUSE,
      position: {
        elapsedTime: this.currentTime,
        updateTime: new Date().getTime()
      },
      duration: this.durationTime,
      speed: this.curSpeed
    });
  }
  ```
  ```
  public setAvSessionPlayState(playbackState: avSession.AVPlaybackState) {
    if (this.avSession) {
      this.avSession.setAVPlaybackState(playbackState, (err: BusinessError) => {
        if (err) {
          Logger.error(TAG, `SetAVPlaybackState BusinessError: code: ${err.code}, message: ${err.message}`);
        } else {
          Logger.info(TAG, 'SetAVPlaybackState successfully');
        }
      });
    }
  }
  ```

#### Background Playback

#### Scenario

Enable video playback to continue when the application moves to the background.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/HwQsdy9PTh-VkipI2w6QhQ/en-us_image_0000002800110086.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BBD03A1BB1D0CD199526FEEE8EBACEB14484B69442882E0B74E00AF7A07B84B)

#### How to Implement

The implementation builds upon the integration with the media controller. It also requires requesting background running permissions, configuring the background mode, and creating a continuous background task.

Background playback depends on proper integration with the media controller. You should first complete the implementation steps outlined in [Integrating with the Media Controller](#integrating-with-the-media-controller).

#### How to Develop

1. In the **module.json5** file, configure the [ohos.permission.KEEP_BACKGROUND_RUNNING](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all#ohospermissionkeep_background_running) permission and the background mode **audioPlayback**.
  ```
  "requestPermissions": [
    {
      "name": "ohos.permission.KEEP_BACKGROUND_RUNNING",
      "reason": "$string:reason_background",
      "usedScene": {
        "abilities": [
          "AvplayerlongvideoAbility"
        ],
        "when": "always"
      }
    }
  ],
  ```
  ```
  "backgroundModes": [
    "audioPlayback"
  ],
  ```
2. Create a background task management class to implement the application (**startContinuousTask**) and cancellation (**stopContinuousTask**) of background tasks. Set the continuous task type to [AUDIO_PLAYBACK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager#backgroundmode), indicating background video playback.
  ```
  public static startContinuousTask(context?: common.UIAbilityContext): void {
    if (!context) {
      return;
    }
    let wantAgentInfo: wantAgent.WantAgentInfo = {
      wants: [
        {
          bundleName: context.abilityInfo.bundleName,
          abilityName: context.abilityInfo.name
        }
      ],
      actionType: wantAgent.OperationType.START_ABILITY,
      requestCode: 0,
      wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
    };
    wantAgent.getWantAgent(wantAgentInfo).then((wantAgentObj) => {
      if (canIUse('SystemCapability.ResourceSchedule.BackgroundTaskManager.Core')) {
        backgroundTaskManager.startBackgroundRunning(context,
          backgroundTaskManager.BackgroundMode.AUDIO_PLAYBACK, wantAgentObj).then(() => {
        }).catch((err: BusinessError) => {
          Logger.error(TAG, `startBackgroundRunning failed, code is ${err.code}, message is ${err.message}`);
        });
      }
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `getWantAgent failed, code is ${err.code}, message is ${err.message}`);
    });
  }
  ```
  ```
  public static stopContinuousTask(context?: common.UIAbilityContext): void {
    if (!context) {
      return;
    }
    if (canIUse('SystemCapability.ResourceSchedule.BackgroundTaskManager.Core')) {
      backgroundTaskManager.stopBackgroundRunning(context).then(() => {
      }).catch((err: BusinessError) => {
        Logger.error(TAG, `stopBackgroundRunning failed, code is ${err.code}, message is ${err.message}`);
      });
    }
  }
  ```
3. During the creation of the AVSession, apply for a continuous background task. During the release of the AVSession, cancel the task.
  ```
  public initAvSession() {
    this.context = AppStorage.get(KeyConstants.KEY_CONTEXT);
    if (!this.context) {
      Logger.error(TAG, 'session create failed : context is undefined');
      return;
    }
    avSession.createAVSession(this.context, 'LONG_VIDEO_SESSION', 'video').then(async (avSession) => {
      this.avSession = avSession;
      BackgroundTaskManager.startContinuousTask(this.context);
      this.setLaunchAbility();
      this.avSession.activate().catch((err: BusinessError) => {
        Logger.error(TAG, `avSession activate failed, code is ${err.code}, message is ${err.message}`);
      });
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `createAVSession failed, code is ${err.code}, message is ${err.message}`);
    });
  }
  ```
  ```
  async unregisterSessionListener() {
    if (!this.avSession) {
      return;
    }
    try {
      this.avSession.off('play');
      this.avSession.off('pause');
      this.avSession.off('playNext');
      this.avSession.off('playPrevious');
      this.avSession.off('setLoopMode');
      this.avSession.off('seek');
    } catch (exception) {
      Logger.error(TAG, `unregisterSessionListener failed: code: ${exception.code}, message: ${exception.message}`);
    }
    BackgroundTaskManager.stopContinuousTask(this.context);
  }
  ```

#### First Frame Display

#### Scenario

Enable the display of the first frame of a video in scenarios such as playback lists or playback windows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/gS9MUozbT8abyoWHBDKa7A/en-us_image_0000002828549981.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=375E8D01F61360E47F85792464684B50FF43950727C7D562FC1D01A390CD0D7A)

#### How to Implement

- Use the fetchFrameByTime() method to obtain the first frame of a local video for display in the video list.
- Set the showFirstFrameOnPrepare attribute of setPlaybackStrategy to true so that AVPlayer displays the first frame of the video.

#### How to Develop

**To display the first frame of a video in the playlist, perform the following steps**:

Use the [fetchFrameByTime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avimagegenerator#fetchframebytime12) method of the **media.AVImageGenerator** instance to obtain the first frame of a local video for display the list.

```
public static async getThumbnailFromVideo(src: string, timeUs: number) {
  let pixelMap: image.PixelMap | undefined;
  let queryOption = media.AVImageQueryOptions.AV_IMAGE_QUERY_NEXT_SYNC;
  let param: media.PixelMapParams = {
    width: 540,
    height: 304
  };
  let generator: media.AVImageGenerator | null = null;
  try {
    let fileDescriptor = await uiContext?.getHostContext()?.resourceManager?.getRawFd(src);
    if (!fileDescriptor) {
      Logger.error(TAG, 'Failed to get file descriptor');
      return null;
    }
    generator = await media.createAVImageGenerator();
    generator.fdSrc = fileDescriptor;
    pixelMap = await generator.fetchFrameByTime(timeUs, queryOption, param);
    await generator.release();
  } catch (exception) {
    Logger.error(TAG, `getThumbnailFromVideo failed, code is ${exception.code}, message is ${exception.message}`);
  }
  return pixelMap;
}
```

**To display the first frame of a video in the playback window, perform the following steps**:

1. Ensure that the [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onstatechange9) method in the AVPlayer instance does not call **this.avPlayer.play()** in the prepared state. If **this.avPlayer.play()** is called, remove it to prevent the video from automatically playing after being loaded.
2. In the **on('stateChange')** method, set **showFirstFrameOnPrepare** of [setPlaybackStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#playbackstrategy12) to **true** in the initialized state.
  ```
  case 'initialized':
    Logger.info(TAG, 'setAVPlayerCallback AVPlayerState initialized called.');
    await this.onInitialized();
    break;
  ```
  ```
  private async onInitialized() {
    if (!this.avPlayer) {
      return;
    }
    this.avPlayer.surfaceId = this.surfaceID;
    try {
      await this.avPlayer.setPlaybackStrategy({
        preferredBufferDuration: 20,
        showFirstFrameOnPrepare: true
      });
    } catch (exception) {
      Logger.error(TAG,
        `setPlaybackStrategy failed. Cause code: ${exception.code}, message: ${exception.message}`);
    }
    this.avPlayer.prepare().catch((err: BusinessError) => {
      Logger.error(TAG, `prepare failed. Code:${err.code}, message:${err.message}`);
    });
  }
  ```

#### Orientation Switching and Rotation Detection

#### Scenario

Enable users to switch between the landscape and portrait modes during video playback.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/Ay45QEf2RmufwhFDRY8kHQ/en-us_image_0000002828669909.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=800A073FD33986BD5CA9169B3D09481445801311C9BF69FB7E52FA54720A53FF)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/pN0-0Db0TiSuszlWauvGHw/en-us_image_0000002800270024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=A311D800E01FAD21249D396213D0C950E7C20F2FDFC9AF5730F344532BCDFDB2)

#### How to Implement

- Set orientation to auto_rotation_restricted to enable sensor-based automatic screen rotation.
- Set window.Orientation to USER_ROTATION_LANDSCAPE or USER_ROTATION_PORTRAIT to manually switch between landscape and portrait modes.

#### How to Develop

**To implement sensor-based automatic screen rotation, perform the following steps**:

In the module-level configuration file **module.json5**, set the [window display orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#orientation9) to **AUTO_ROTATION_RESTRICTED**.

```
"orientation": "auto_rotation_restricted",
```

**To implement manual orientation switching via button clicks, perform the following steps**:

1. Encapsulate the orientation switching method.
  ```
  setMainWindowOrientation(orientation: window.Orientation, callback?: Function): void {
    if (this.mainWindowClass === undefined) {
      Logger.error(TAG, 'MainWindowClass is undefined');
      return;
    }
    this.mainWindowClass.setPreferredOrientation(orientation).then(() => {
      callback?.();
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `Failed to set the ${orientation} of main window. Code:${err.code}, message:${err.message}`);
    });
  }
  ```
2. Set **window.Orientation** to **USER_ROTATION_LANDSCAPE** when the landscape playback button is tapped.
  ```
  this.windowUtil.setMainWindowOrientation(window.Orientation.USER_ROTATION_LANDSCAPE);
  ```
3. Set **window.Orientation** to **USER_ROTATION_PORTRAIT** when the back button is tapped.
  ```
  this.windowUtil.setMainWindowOrientation(window.Orientation.USER_ROTATION_PORTRAIT);
  ```

#### Seamless Video Transition

#### Scenario

Enable the video to continue playback from the original position without interruption after a switching between landscape and portrait modes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/2sGhTZZCRKOfdvNL69aitw/en-us_image_0000002800110088.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC08F0E6AA043BC7D9861D6A080054E10AE29DD164054ACAFEB5D7DD0358D1F3)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/MFGVWSrAQMCYpWng0t4q9A/en-us_image_0000002828549983.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC337402A183AFA85388B2321A6FB33EF51A8C814AC2A0313B49739E776A924E)

#### How to Implement

Video playback is implemented based on [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) and [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent). When the screen orientation is switched between landscape and portrait, [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) can continue playing the video from the original progress. Therefore, no additional development is required.

#### Sample Code

[Long Video Playback Using AVPlayer](https://gitcode.com/harmonyos_samples/avplayer-long-video)
