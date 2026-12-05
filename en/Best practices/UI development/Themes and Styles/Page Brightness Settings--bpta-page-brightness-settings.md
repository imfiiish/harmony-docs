---
title: "Page Brightness Settings"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-page-brightness-settings
fileName: bpta-page-brightness-settings
lang: en
section: "Best practices > UI development > Themes and Styles"
updated: "2026-11-23 13:48:44"
---
# Page Brightness Settings

#### Overview

Setting page-specific screen brightness levels is typically required for pages used for playing videos or displaying payment codes. These pages allow users to adjust the screen brightness, which will automatically revert to the system settings when users navigate away from the page.

This section breaks down the two typical scenarios of video playback and payment code display, helping you to understand and master the process and details of page-specific brightness setting development.

- Brightness Adjustment of Video Playback Pages
- Setting Video Playback Pages to Always On
- Setting Payment Code Pages to the Maximum Screen Brightness

#### How to Implement

Brightness control is implemented on the window level. Once set, the brightness remains constant until explicitly changed. The setting only takes effect within the app and is restored to the default value when the app is exited.

A window serves as a medium for brightness setting. Changing the window's brightness affects all pages within that window. Therefore, a mechanism is required to record the current page and listen for page changes in order to dynamically set the brightness for different pages.

- Listening for page changes: uiObserver.on('navDestinationUpdate')
- Setting the brightness: setWindowBrightness
- Keeping the screen on: setWindowKeepScreenOn

#### Adjusting the Video Playback Page Brightness

#### Scenario

When users are watching a video, they can adjust the screen brightness on the video page. Once they leave the video page, the brightness on other pages stays at the system settings. When they come back to the video page, the brightness is automatically restored to the previously saved value.

#### How to Develop

Screen brightness adjustment:

1. Maintain the mapping between a page and the brightness.
  ```
  private static brightnessMap: Map<string, number> =
    new Map([[Constants.NAV_DESTINATION_DEFAULT, this.DEFAULT_BRIGHTNESS],
      [Constants.NAV_DESTINATION_ITEM_PAY_CODE, this.MAX_BRIGHTNESS]]);
  ```
2. Add the **Slider** component to the video player component.
  ```
  build() {
    Stack({ alignContent: Alignment.Start }) {
      Video({
        src: $rawfile('video1.mp4'),
        previewUri: $r('app.media.img_preview'),
      })
        .loop(true)
        .width(Constants.FULL_PERCENT)
        .height(Constants.FULL_PERCENT)
        .onStart(() => {
          this.brightnessViewModel.setWindowKeepScreenState(true);
        })
        .onPause(() => {
          this.brightnessViewModel.setWindowKeepScreenState(false);
        })
      Slider({
        value: this.currentBrightness,
        min: 0,
        max: 1,
        step: 0.01,
        style: SliderStyle.InSet,
        direction: Axis.Vertical,
        reverse: true
      })
        .trackColor('#66A0A0A4')
        .blockColor(Color.Transparent)
        .selectedColor(Color.White)
        .height('80%')
        .margin({ left: 24, bottom: 24 })
        .onChange((value: number, mode: SliderChangeMode) => { // Slider onChange callback
          if (mode === SliderChangeMode.Moving) {
            this.sliderOpacity = 1;
            this.brightnessViewModel.updateVideoBrightness(value);
          } else if (mode === SliderChangeMode.End) {
            this.sliderOpacity = 0;
          }
        })
        .opacity(this.sliderOpacity)
        .animation({
          duration: 300
        })
    }
    .width(Constants.FULL_PERCENT)
    .height(184)
  }
  ```
3. Use **Slider** to adjust the screen brightness and cache the set value.
  ```
  /**
   * Video playback page brightness adjustment execution function
   *
   * @param brightness Brightness value
   */
  public static updateVideoBrightness(brightness: number): void {
    BrightnessUtil.setBrightness(brightness, Constants.SET_BRIGHTNESS_SLIDE);
    BrightnessUtil.brightnessMap.set(Constants.NAV_DESTINATION_ITEM_VIDEO, brightness);
  }
  ```
4. The default screen brightness is restored when the home screen is returned. When the video playback page is accessed again, the screen brightness is automatically restored to the value set last time.
  ```
  // Switch and listen to the routing page, and set the brightness of the cached page.
  private navDestinationUpdateCallBack: Callback<NavDestinationInfo> = (info: NavDestinationInfo): void => {
    switch (info.state) {
      case uiObserver.NavDestinationState.ON_SHOWN:
        BrightnessUtil.setBrightness(info.name as string, Constants.SET_BRIGHTNESS_CLICK);
        BrightnessUtil.setStateBarContentColor(info.name as string, '#FFFFFF');
        break;
      case uiObserver.NavDestinationState.ON_HIDDEN:
      case uiObserver.NavDestinationState.ON_BACKPRESS:
        BrightnessUtil.setBrightness(Constants.NAV_DESTINATION_DEFAULT, Constants.SET_BRIGHTNESS_CLICK);
        BrightnessUtil.setStateBarContentColor(info.name as string, '#000000');
        break;
      default:
        break;
    }
  };
  
  public registerNavigationListener(): void {
    uiObserver.on('navDestinationUpdate', this.navDestinationUpdateCallBack);
  }
  
  public unRegisterNavigationListener(): void {
    uiObserver.off('navDestinationUpdate', this.navDestinationUpdateCallBack);
  }
  ```

#### Demo

**Figure 1**Video playback page

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/BcEE4N4KSbCzEvDO7jfY0Q/en-us_image_0000002795565304.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=635075CBFE8CC3FE0DD1D43BDD85F5532100A8DDF0E8A763B973B102B27CBB2F)

Note: This screen recording does not reflect the brightness changes. The actual screen prevails.

#### Keeping the Screen Always On for the Video Playback Page

#### Scenario

During video playback, even if no screen interaction operation is performed, some users want to keep the screen always on until the video playback is complete or the video playback page is exited.

#### How to Develop

1. Keep the screen always on during video playback, and cancel the screen always on when the video is paused or the page is exited.
  ```
  Video({
    src: $rawfile('video1.mp4'),
    previewUri: $r('app.media.img_preview'),
  })
    .loop(true)
    .width(Constants.FULL_PERCENT)
    .height(Constants.FULL_PERCENT)
    .onStart(() => {
      this.brightnessViewModel.setWindowKeepScreenState(true);
    })
    .onPause(() => {
      this.brightnessViewModel.setWindowKeepScreenState(false);
    })
  ```
2. Call the API for setting the screen to be always on.
  ```
  /**
   * Keep screen brightness
   *
   * @param isKeepOn true: Enable the always-on feature; false: Disable the always-on feature.
   */
  public static setWindowKeepScreenState(isKeepOn: boolean): void {
    try {
      BrightnessUtil.windowClass?.setWindowKeepScreenOn(isKeepOn, (err: BusinessError) => {
        const errCode: number = err.code;
        if (errCode) {
          hilog.error(0x0000, TAG, `Failed set window keep screen state, errorCode: ${err.code}`);
          return;
        }
        hilog.info(0x0000, TAG, `Success set window keep screen state`);
      });
    } catch (err) {
      hilog.error(0x0000, TAG, `Failed set window keep screen state, errorCode: ${err.code}`);
    }
  }
  ```

#### Demo

See Figure 1.

Note: This screen recording does not reflect the brightness changes. The actual screen prevails.

#### Setting Payment Code Pages to the Maximum Screen Brightness

#### Scenario

For some apps that provide the payment feature, when a user accesses the payment code page, the app automatically sets the screen brightness to its maximum level. When the user exits the payment code page, the default screen brightness is restored.

#### How to Develop

1. Maintain the mapping between a page and the brightness in the memory.
  ```
  private static brightnessMap: Map<string, number> =
    new Map([[Constants.NAV_DESTINATION_DEFAULT, this.DEFAULT_BRIGHTNESS],
      [Constants.NAV_DESTINATION_ITEM_PAY_CODE, this.MAX_BRIGHTNESS]]);
  ```
2. Listen for the page switching event. When users access the payment code page, set the brightness to its maximum value. When users return to the home page, revert the brightness to the default level.
  ```
  // Switch and listen to the routing page, and set the brightness of the cached page.
  private navDestinationUpdateCallBack: Callback<NavDestinationInfo> = (info: NavDestinationInfo): void => {
    switch (info.state) {
      case uiObserver.NavDestinationState.ON_SHOWN:
        BrightnessUtil.setBrightness(info.name as string, Constants.SET_BRIGHTNESS_CLICK);
        BrightnessUtil.setStateBarContentColor(info.name as string, '#FFFFFF');
        break;
      case uiObserver.NavDestinationState.ON_HIDDEN:
      case uiObserver.NavDestinationState.ON_BACKPRESS:
        BrightnessUtil.setBrightness(Constants.NAV_DESTINATION_DEFAULT, Constants.SET_BRIGHTNESS_CLICK);
        BrightnessUtil.setStateBarContentColor(info.name as string, '#000000');
        break;
      default:
        break;
    }
  };
  
  public registerNavigationListener(): void {
    uiObserver.on('navDestinationUpdate', this.navDestinationUpdateCallBack);
  }
  
  public unRegisterNavigationListener(): void {
    uiObserver.off('navDestinationUpdate', this.navDestinationUpdateCallBack);
  }
  ```

#### Demo

**Figure 2**Payment code page

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/exguI17jTR-yNHqr8GW3tw/en-us_image_0000002795405366.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA894EB4118C9495CF9A11250897FF6CBF4CC03C1E037F300690A178BBF15D96)

Note: This screen recording does not reflect the brightness changes. The actual screen prevails.

#### Sample Code

- Page Brightness Adjustment
