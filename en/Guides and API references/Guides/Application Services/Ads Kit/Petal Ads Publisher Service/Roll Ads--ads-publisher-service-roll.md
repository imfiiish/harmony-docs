---
title: "Roll Ads"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-roll
fileName: ads-publisher-service-roll
lang: en
section: "Guides and API references > Guides > Application Services > Ads Kit > Petal Ads Publisher Service"
updated: "2026-12-02 11:49:17"
---
# Roll Ads

#### Use Cases

Pre-roll, mid-roll, or post-roll ads are video or image ads inserted before, during, or after video playback.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/m8-YEpNmSz6iQZGaFlb_2A/en-us_image_0000002800110284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9E183C3A0856BE0A6B1DC135F77C88CCACF353213485542E3DA540D6B6D0EB9)

#### Constraints

This ad format supports phones, tablets, and PCs/2-in-1 devices.

For a PC/2-in-1 device, ensure that the Intelligent Promotion Service version on the device is 8.4.80.300 or later. You can check the version by going to **Settings** > **Apps & services** > **More apps**.

#### API Description

| API | Description |
| --- | --- |
| [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad)(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void | Requests an ad for a single ad unit. It uses **AdRequestParams** and **AdOptions** for setting ad request parameters and **AdLoadListener** for listening for ad request callbacks. |
| [AdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent)({ads: advertising.Advertisement[], displayOptions: advertising.AdDisplayOptions, interactionListener: advertising.AdInteractionListener, @BuilderParam adRenderer?: () => void, @Prop rollPlayState?: number}) | Displays ads. It uses **AdDisplayOptions** for setting ad display parameters and **AdInteractionListener** for listening for ad status callbacks. Note: To ensure that ads can be correctly displayed, this API must be used together with the ad request API. |

#### Development Procedure

#### Requesting an Ad

1. Import required modules.
  ```
  import { abilityAccessCtrl, common, PermissionRequestResult } from '@kit.AbilityKit';
  import { AdComponent, advertising, identifier } from '@kit.AdsKit';
  // ...
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Obtain the OAID.
  To push ads to users more precisely, add the **oaid** attribute to [AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams).
  Follow the [description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/oaid-service) to obtain the OAID.
  When using the test ad unit provided in the following example, you must obtain the OAID.
3. Request an ad for a single ad unit.
  Create an **AdLoader** object, use the [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad) method of **AdLoader** to request the ad, and use [AdLoadListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adloadlistener) to track the ad loading status.
  To request a roll ad, set the **totalDuration** parameter in [AdOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adoptions).
  The following table describes the key parameters for requesting an ad.
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | adType | number | No | Type of the requested ad. The value is **60** for roll ads. If this parameter is left empty, the native ad type is used by default. |
  | adId | string | Yes | Ad unit ID. - For ad debugging purposes, you can use the test ad unit ID **o2e960bnfz**. - For official ad delivery, you need to apply for a formal ad unit ID. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, and sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846). |
  | oaid | string | No | OAID, which is used for personalized ad delivery. If this parameter is left empty, personalized ads cannot be obtained. |
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    // Ad content returned by the request.
    @State ads: advertising.Advertisement[] = [];
    // ...
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    aboutToAppear(): void {
      // Call loadAd to load an ad.
      void this.loadAd().catch((error: BusinessError) => {
        hilog.error(0x0000, 'testTag', `Failed to loadAd. Code is ${error.code}, message is ${error.message}`);
      });
    }
  
    // ...
  
    build() {
      // ...
    }
  
    // ...
  
    private async loadAd(): Promise<void> {
      // Ad request callback listener.
      const adLoadListener: advertising.AdLoadListener = {
        onAdLoadFailure: (errorCode: number, errorMsg: string) => {
          hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
        },
        onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
          hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
          this.ads = ads;
        }
      };
      // Ad request parameters.
      const adRequestParams: advertising.AdRequestParams = {
        // 'o2e960bnfz' is a dedicated test ad unit ID. Before releasing your app, replace the test ad unit ID with the formal one.
        adId: 'o2e960bnfz',
        // Roll ad.
        adType: 60,
        // Used to distinguish normal online requests from asset preload requests. **true**: asset preload request; **false**: normal online request.
        isPreload: false,
        // OAID.
        oaid: await requestOAID(this.context)
      };
      // Ad configuration parameters, which can be set based on the project requirements.
      const adOptions: advertising.AdOptions = {
        // Set the roll ad display duration (mandatory for roll ads).
        totalDuration: 30
      };
      // Create an AdLoader ad object.
      const adLoader: advertising.AdLoader = new advertising.AdLoader(this.context);
      try {
        // Call the API for requesting ads.
        adLoader.loadAd(adRequestParams, adOptions, adLoadListener);
      } catch (e) {
        hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${e.code}, message is ${e.message}`);
      }
    }
  }
  
  async function requestOAID(context: Context): Promise<string | undefined> {
    // Request user permission for Activity tracking for this app.
    let isPermissionGranted: boolean = false;
    try {
      const atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      const result: PermissionRequestResult =
        await atManager.requestPermissionsFromUser(context, ['ohos.permission.APP_TRACKING_CONSENT']);
      isPermissionGranted = result.authResults[0] === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    } catch (err) {
      hilog.error(0x0000, 'testTag', `Failed to request permission. Code is ${err.code}, message is ${err.message}`);
    }
    if (isPermissionGranted) {
      hilog.info(0x0000, 'testTag', 'Succeeded in requesting permission');
      try {
        const oaid = await identifier.getOAID();
        hilog.info(0x0000, 'testTag', 'Succeeded in getting OAID');
        return oaid;
      } catch (err) {
        hilog.error(0x0000, 'testTag', `Failed to get OAID. Code is ${err.code}, message is ${err.message}`);
      }
    } else {
      hilog.error(0x0000, 'testTag', 'Failed to request permission. User rejected');
    }
    return undefined;
  }
  ```

#### Displaying an Ad

1. Import required modules.
  ```
  import { abilityAccessCtrl, common, PermissionRequestResult } from '@kit.AbilityKit';
  import { AdComponent, advertising, identifier } from '@kit.AdsKit';
  import { window } from '@kit.ArkUI';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Display the ad.
  When an ad is displayed, use [AdInteractionListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adinteractionlistener) to listen for ad status callbacks. The following table describes the details.
  | Callback Status | Description | Extended Information | Suggestion |
  | --- | --- | --- | --- |
  | onAdFail | An ad fails to load. | - | This callback is triggered when an ad fails to be displayed. Hide the ad component and play the main video in this case. |
  | onPortrait | The back button is tapped when the device is in full-screen mode. | - | This callback is triggered when the back button is tapped when the device is in full-screen mode. In this case, set screen orientation to portrait, display the navigation bar, status bar, and bottom navigation bar as required, and set the ad component width and height. |
  | onLandscape | The full-screen button is tapped when the device is in portrait mode. | - | This callback is triggered when the full-screen button is tapped when the device is in portrait mode. In this case, set screen orientation to landscape, hide the navigation bar, status bar, and bottom navigation bar as required, and set the ad component width and height. |
  | onMediaProgress | The ad playback progress changes. | - **playTime**: The value is of the number type and indicates the ad playback duration, in milliseconds. - **percentage**: The value is of the number type and indicates the ad playback progress, in percentage. | - |
  | onMediaStart | The ad playback starts. | - **playTime**: The value is of the number type and indicates the ad playback duration, in milliseconds. | - |
  | onMediaPause | The ad playback is paused. | - **playTime**: The value is of the number type and indicates the ad playback duration, in milliseconds. | - |
  | onMediaStop | The ad playback stops. | - **playTime**: The value is of the number type and indicates the ad playback duration, in milliseconds. | - |
  | onMediaComplete | The ad playback is complete. | - **playTime**: The value is of the number type and indicates the ad playback duration, in milliseconds. | This callback is triggered when a single ad finishes playing. Once all ads have finished playing, hide the ad component and play the main video. |
  | onMediaError | An ad fails to be played. | - **playTime**: The value is of the number type and indicates the ad playback duration, in milliseconds. The value **-1** indicates an exception. - **errorCode**: The value is of the number type and indicates the error code ID. - **errorMsg**: The value is of the string type and indicates the error message. For details about the error codes, please refer to AVPlayer.[on('error')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onerror9). | - |
  | onMediaCountdown | The ad playback countdown is updated. | - **countdownTime**: The value is of the number type and indicates the countdown duration, in seconds. | This callback is triggered when the ad countdown is updated. The countdown control needs to be drawn based on the countdown duration in the extended information. |
  | onBackClicked | The back button is tapped. | - | This callback is triggered when the back button is tapped in non-full-screen mode or when full-screen mode is locked by the system. In this case, the app should return to the previous page. |
  | onAdClick | An ad is clicked. | - | - |
  Use **AdComponent** to display a roll ad. Take a pre-roll ad as an example. After the ad is played, the main video will be played.
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    // Ad content returned by the request.
    @State ads: advertising.Advertisement[] = [];
    // Countdown text.
    @State countDownText: string = '';
    // Roll ad playback status.
    @State rollPlayState: number = 1;
    // Whether to play the main video.
    @State isPlayVideo: boolean = false;
    // Video aspect ratio.
    @State ratio: number = 16 / 9;
    // Ad display parameters. You can set the parameters based on the project requirements.
    private adDisplayOptions: advertising.AdDisplayOptions = {
      // Whether to mute the ad.
      mute: true
    };
    // Number of roll ads that have been played.
    private playedAdSize: number = 0;
    // Used to render the countdown in the upper right corner.
    private countDownTxtPlaceholder: string = '%d | No ads for VIP members';
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    // ...
  
    aboutToDisappear(): void {
      // Set screen orientation to the default value. You can change the value based on the project requirements.
      void this.setWindowPreferredOrientation(window.Orientation.UNSPECIFIED).catch((error: BusinessError) => {
        hilog.error(0x0000, 'testTag',
          `Failed to setWindowPreferredOrientation. Code is ${error.code}, message is ${error.message}`);
      });
      // Display the navigation bar, status bar, and bottom navigation bar. You can change the value based on the project requirements.
      void this.setWindowSystemBar(['status', 'navigation']).catch((error: BusinessError) => {
        hilog.error(0x0000, 'testTag',
          `Failed to setWindowSystemBar. Code is ${error.code}, message is ${error.message}`);
      });
    }
  
    build() {
      Stack({ alignContent: Alignment.TopEnd }) {
        if (!this.isPlayVideo && this.ads.length > 0) {
          AdComponent({
            ads: [...this.ads],
            rollPlayState: this.rollPlayState,
            displayOptions: this.adDisplayOptions,
            interactionListener: {
              // Ad status change callback.
              onStatusChanged: (status: string, ad: advertising.Advertisement, data: string) => {
                switch (status) {
                  case 'onAdFail':
                    hilog.error(0x0000, 'testTag', 'Status is onAdFail');
                    this.isPlayVideo = true;
                    break;
                  case 'onPortrait':
                    hilog.info(0x0000, 'testTag', 'Status is onPortrait');
                    // Set the screen orientation to portrait.
                    void this.setWindowPreferredOrientation(window.Orientation.PORTRAIT).catch((error: BusinessError) => {
                      hilog.error(0x0000, 'testTag',
                        `Failed to setWindowPreferredOrientation. Code is ${error.code}, message is ${error.message}`);
                    });
                    // Display the navigation bar, status bar, and bottom navigation bar.
                    void this.setWindowSystemBar(['status', 'navigation']).catch((error: BusinessError) => {
                      hilog.error(0x0000, 'testTag',
                        `Failed to setWindowSystemBar. Code is ${error.code}, message is ${error.message}`);
                    });
                    // In portrait mode, revert to the original aspect ratio.
                    this.ratio = 16 / 9;
                    break;
                  case 'onLandscape':
                    hilog.info(0x0000, 'testTag', 'Status is onLandscape');
                    // Set the screen orientation to landscape.
                    void this.setWindowPreferredOrientation(window.Orientation.LANDSCAPE)
                      .catch((error: BusinessError) => {
                      hilog.error(0x0000, 'testTag',
                        `Failed to setWindowPreferredOrientation. Code is ${error.code}, message is ${error.message}`);
                    });
                    // Hide the navigation bar, status bar, and bottom navigation bar.
                    void this.setWindowSystemBar([]).catch((error: BusinessError) => {
                      hilog.error(0x0000, 'testTag',
                        `Failed to setWindowSystemBar. Code is ${error.code}, message is ${error.message}`);
                    });
                    // Ignore the aspect ratio in landscape mode.
                    this.ratio = -1;
                    break;
                  case 'onMediaProgress':
                    hilog.info(0x0000, 'testTag', 'Status is onMediaProgress');
                    break;
                  case 'onMediaStart':
                    hilog.info(0x0000, 'testTag', 'Status is onMediaStart');
                    break;
                  case 'onMediaPause':
                    hilog.info(0x0000, 'testTag', 'Status is onMediaPause');
                    break;
                  case 'onMediaStop':
                    hilog.info(0x0000, 'testTag', 'Status is onMediaStop');
                    break;
                  case 'onMediaComplete':
                    hilog.info(0x0000, 'testTag', 'Status is onMediaComplete');
                    // After all ads have finished playing, the main video starts to be played.
                    this.playedAdSize++;
                    if (this.playedAdSize === this.ads.length) {
                      this.isPlayVideo = true;
                    }
                    break;
                  case 'onMediaError':
                    hilog.error(0x0000, 'testTag', 'Status is onMediaError');
                    break;
                  case 'onMediaCountdown':
                    hilog.info(0x0000, 'testTag', 'Status is onMediaCountdown');
                    const parseData: Record<string, Object> = this.safeParseData(data);
                    this.countDownText = this.countDownTxtPlaceholder.replace('%d', String(parseData.countdownTime));
                    break;
                  case 'onBackClicked':
                    hilog.info(0x0000, 'testTag', 'Status is onBackClicked');
                    this.getUIContext().getRouter().back();
                    break;
                  case 'onAdClick':
                    hilog.info(0x0000, 'testTag', 'Status is onAdClick');
                    break;
                  default:
                    break;
                }
              }
            }
          })
            .visibility(!this.isPlayVideo ? Visibility.Visible : Visibility.None)
            .width('100%')
            .height('100%')
  
          Text(this.countDownText)
            .fontSize(12)
            .lineHeight(12)
            .maxLines(1)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
            .textOverflow({ overflow: TextOverflow.Ellipsis })
            .backgroundColor('#66000000')
            .border({ radius: 25 })
            .padding(8)
            .margin(16)
            .height(24)
            .onClick(() => {
              hilog.info(0x0000, 'testTag', 'OnVipClicked, do something...');
              this.isPlayVideo = true;
            })
            .visibility(this.countDownText ? Visibility.Visible : Visibility.None)
        }
  
        Video({
          // Video to be played after the ad playback is complete. Set this parameter based on the project requirements.
          src: $rawfile('videoTest.mp4'),
          // Preview image of the video to be played. Set this parameter based on the project requirements.
          previewUri: $r('app.media.video_preview'),
          controller: new VideoController()
        })
          .visibility(this.isPlayVideo ? Visibility.Visible : Visibility.None)
          .autoPlay(this.isPlayVideo)
          .controls(false)
          .width('100%')
          .height('100%')
      }
      .width('100%')
      .height('100%')
      .aspectRatio(this.ratio)
    }
  
    private async setWindowPreferredOrientation(orientation: Orientation): Promise<void> {
      try {
        const win: window.Window = await window.getLastWindow(this.context);
        await win.setPreferredOrientation(orientation);
      } catch (e) {
        hilog.error(0x0000, 'testTag', `Failed to set preferred orientation. Code is ${e.code}, message is ${e.message}`);
      }
    }
  
    private async setWindowSystemBar(names: Array<'status' | 'navigation'>): Promise<void> {
      try {
        const win: window.Window = await window.getLastWindow(this.context);
        await win.setWindowSystemBarEnable(names);
      } catch (e) {
        hilog.error(0x0000, 'testTag', `Failed to set window system bar. Code is ${e.code}, message is ${e.message}`);
      }
    }
  
    private safeParseData(data: string): Record<string, Object> {
      try {
        if (typeof data === 'string') {
          return JSON.parse(data);
        }
        return JSON.parse(JSON.stringify(data));
      } catch (e) {
        hilog.error(0x0000, 'testTag', `Failed to parse data. Code is ${e.code}, message is ${e.message}`);
      }
      return {};
    }
  
    // ...
  }
  ```

#### Testing a Roll Ad

When testing roll ads, use the dedicated test ad unit IDs to load test ads. This avoids invalid ad clicks during the test.

Test ad unit IDs are used only for function debugging and cannot be used for ad monetization. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit, and replace the test ad unit ID with the formal one. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846).

The following table lists the dedicated ad unit IDs for roll ad testing.

| Ad Format | Test Ad Unit ID | Display Format | Aspect Ratio | Promotion Type |
| --- | --- | --- | --- | --- |
| Roll ad | o2e960bnfz | Video | 16:9 | App download |
| Roll ad | v6dk3uf538 | Video | 16:9 | Web page promotion |
