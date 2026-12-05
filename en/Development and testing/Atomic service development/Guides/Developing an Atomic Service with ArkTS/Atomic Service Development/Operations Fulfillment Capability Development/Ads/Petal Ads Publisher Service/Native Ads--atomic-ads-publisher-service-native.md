---
title: "Native Ads"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-ads-publisher-service-native
fileName: atomic-ads-publisher-service-native
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Ads > Petal Ads Publisher Service"
updated: "2026-11-19 02:50:28"
---
# Native Ads

#### Use Cases

Native ads are image or video ads that fit seamlessly into your app's content and custom UI. They deliver valuable information through a cohesive user experience without being disruptive.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/QEztk6NxQEKJAcBeA0XM6A/en-us_image_0000002816266867.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=11C588EC5902F304A3A0BEB1960F3E402C20B531481512CEBB8D02105566BAC6)

#### Constraints

This ad format supports phones, tablets, and PCs/2-in-1 devices.

For a PC/2-in-1 device, ensure that the Intelligent Promotion Service version on the device is 8.4.80.300 or later. You can check the version by going to **Settings** > **Apps & services** > **More apps**.

#### API Description

| API | Description |
| --- | --- |
| [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad)(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void | Requests an ad for a single ad unit. It uses **AdRequestParams** and **AdOptions** for setting ad request parameters and **AdLoadListener** for listening for ad request callbacks. |
| [loadAdWithMultiSlots](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadadwithmultislots)(adParams: AdRequestParams[], adOptions: AdOptions, listener: MultiSlotsAdLoadListener): void | Requests ads for multiple ad units. It uses **AdRequestParams[]** and **AdOptions** for setting ad request parameters and **MultiSlotsAdLoadListener** for listening for ad request callbacks. |
| [AdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent)({ads: Array<advertising.Advertisement>, displayOptions: advertising.AdDisplayOptions, interactionListener: advertising.AdInteractionListener, @BuilderParam adRenderer?: () => void, @Prop rollPlayState?: number}) | Displays ads. It uses **AdDisplayOptions** for setting ad display parameters and **AdInteractionListener** for listening for ad status callbacks. Note: To ensure that ads can be correctly displayed, this API must be used together with the ad request API. |

#### Recommended AdComponent Width and Height

| Format | Recommended Width and Height |
| --- | --- |
| In-feed native ad | **width**: The width should match the in-feed content. **height**: You do not need to set this parameter. |
| Native card ad | **width**: 312 vp **height**: 284 vp |

#### Development Procedure

#### Requesting an Ad

1. Import required modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { advertising } from '@kit.AdsKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Request an ad.
  To request an ad, you must create an **AdLoader** object.
  - To request an ad for a single ad unit, use the loadAd method of AdLoader to request the ad, and use AdLoadListener to track the ad loading status.
  - To request ads for multiple ad units, use the loadAdWithMultiSlots method of AdLoader to request the ads, and use MultiSlotsAdLoadListener to track the ad loading status.
  The following table describes the key parameters for requesting an ad.
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | adType | number | No | Type of the requested ad. The value is **3** for native ads. If this parameter is left empty, the native ad type is used by default. |
  | adId | string | Yes | Ad unit ID. - For ad debugging purposes, use the following test ad unit IDs: **s7moc0jc6m** (native video ads), **h8asowxwhq** (native large image ads), **k94abyn2z4** (native small image ads), and **o7dj7qsbvy** (native three-image ads). - For official ad delivery, you need to apply for a formal ad unit ID. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, and sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846). |
  The following sample code shows how to request ads for multiple ad units:
  ```
  @Entry
  @Component
  struct Index {
    @State ads: advertising.Advertisement[] = [];
    // ...
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    aboutToAppear(): void {
      // Call loadAd to load an ad.
      // ...
    }
  
    private async loadAd(...adIds: string[]): Promise<void> {
      // Ad request parameters.
      const adRequestParamsArray: advertising.AdRequestParams[] = [];
      // ...
      for (const adId of adIds) {
        adRequestParamsArray.push({
          // Ad unit ID.
          adId: adId,
          // Native ad.
          adType: 3,
          // This is an extended parameter for native ads, specifying whether to directly return the ad without waiting for the download of all ad assets.
          enableDirectReturnVideoAd: true,
          // ...
        });
      }
      // Ad configuration parameters, which can be set based on the project requirements.
      const adOptions: advertising.AdOptions = {};
      // Ad request callback listener.
      const multiSlotsAdLoaderListener: advertising.MultiSlotsAdLoadListener = {
        onAdLoadFailure: (errorCode: number, errorMsg: string) => {
          hilog.error(0x0000, 'testTag', `Failed to load multiSlots ad. Code is ${errorCode}, message is ${errorMsg}`);
        },
        onAdLoadSuccess: (ads: Map<string, Array<advertising.Advertisement>>) => {
          hilog.info(0x0000, 'testTag', 'Succeeded in loading multiSlots ad');
          const returnAds: advertising.Advertisement[] = [];
          ads.forEach((adsArray) => returnAds.push(...adsArray));
          this.ads = returnAds;
        }
      };
      // Create an AdLoader ad object.
      const adLoader: advertising.AdLoader = new advertising.AdLoader(this.context);
      try {
        // Call the API for requesting ads.
        adLoader.loadAdWithMultiSlots(adRequestParamsArray, adOptions, multiSlotsAdLoaderListener);
      } catch (e) {
        hilog.error(0x0000, 'testTag', `Failed to load multiSlots ad. Code is ${e.code}, message is ${e.message}`);
      }
    }
  
    build() {
      // ...
    }
  
    // ...
  }
  ```

#### Displaying an Ad

1. Import required modules.
  ```
  import { AdComponent, advertising } from '@kit.AdsKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Display the ad.
  When an ad is displayed, use [AdInteractionListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adinteractionlistener) to listen for ad status callbacks. The following table describes the details.
  | Callback Status | Description | Suggestion |
  | --- | --- | --- |
  | onAdOpen | An ad is opened. | - |
  | onAdClick | An ad is clicked. | - |
  | onAdClose | An ad is closed. | This callback is triggered when a user provides negative feedback or closes an ad. Hide the ad component in this case. The callback status contains the specific reason for closing the ad. For details, please refer to the [data description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#onstatuschanged). |
  | onAdFail | An ad fails to load. | This callback is triggered when an ad fails to be displayed. Hide the ad component in this case. |
  In the in-feed native ad scenario, the height of the ad display component [AdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent) does not need to be explicitly set. This component will automatically adjust the height to adapt to the content to be displayed.
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    @State ads: advertising.Advertisement[] = [];
    @State visibilityState: Visibility = Visibility.Visible;
    // ...
  
    build() {
      Column() {
        if (this.ads.length > 0) {
          this.inFeedNativeAd(this.ads[0]);
          // ...
        }
      }
      .width('100%')
      .height('100%')
    }
  
    @Builder
    inFeedNativeAd(ad: advertising.Advertisement): void {
      Row() {
        AdComponent({
          ads: [ad],
          // Ad display parameters, which can be set based on the project requirements.
          displayOptions: {
            // Whether to mute the ad.
            mute: true
          },
          interactionListener: {
            onStatusChanged: (status: string, ad: advertising.Advertisement, data: string) => {
              switch (status) {
                case 'onAdOpen':
                  hilog.info(0x0000, 'testTag', 'Status is onAdOpen');
                  break;
                case 'onAdClick':
                  hilog.info(0x0000, 'testTag', 'Status is onAdClick');
                  break;
                case 'onAdClose':
                  hilog.info(0x0000, 'testTag', 'Status is onAdClose');
                  this.visibilityState = Visibility.None;
                  break;
                case 'onAdFail':
                  hilog.error(0x0000, 'testTag', 'Status is onAdFail');
                  this.visibilityState = Visibility.None;
                  break;
              }
            }
          }
        })
        // For in-feed native ads, you are not advised to set the height. It is recommended that you set the width to 100% to fill the parent container.
          .width('100%')
      }
      .width('100%')
      .padding({ left: 16, right: 16 })
      .visibility(this.visibilityState)
    }
  
    // ...
  }
  ```
  The native card ad has fixed dimensions of 312 vp x 284 vp, and [AdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent) can be centered within the layout.
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    @State ads: advertising.Advertisement[] = [];
    @State visibilityState: Visibility = Visibility.Visible;
    // ...
  
    build() {
      Column() {
        if (this.ads.length > 0) {
          // ...
          this.nativeCardAd(this.ads[0]);
        }
      }
      .width('100%')
      .height('100%')
    }
  
    // ...
  
    @Builder
    nativeCardAd(ad: advertising.Advertisement): void {
      Row() {
        AdComponent({
          ads: [ad],
          // Ad display parameters, which can be set based on the project requirements.
          displayOptions: {
            // Whether to mute the ad.
            mute: true
          },
          interactionListener: {
            onStatusChanged: (status: string, ad: advertising.Advertisement, data: string) => {
              switch (status) {
                case 'onAdOpen':
                  hilog.info(0x0000, 'testTag', 'Status is onAdOpen');
                  break;
                case 'onAdClick':
                  hilog.info(0x0000, 'testTag', 'Status is onAdClick');
                  break;
                case 'onAdClose':
                  hilog.info(0x0000, 'testTag', 'Status is onAdClose');
                  this.visibilityState = Visibility.None;
                  break;
                case 'onAdFail':
                  hilog.error(0x0000, 'testTag', 'Status is onAdFail');
                  this.visibilityState = Visibility.None;
                  break;
              }
            }
          }
        })
        // For native card ads, the width and height are fixed (312 vp x 284 vp).
          .width(312)
          .height(284)
      }
      .width('100%')
      // The ad cannot fill the parent container due to the fixed dimensions, so it is centered within the layout.
      .justifyContent(FlexAlign.Center)
      .visibility(this.visibilityState)
    }
  }
  ```

#### Testing a Native Ad

When testing native ads, use test ad unit IDs, which are used only for debugging and cannot be used for ad monetization. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit, and replace the test ad unit ID with the formal one. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846).

The following table lists the dedicated ad unit IDs for native ad testing.

| Ad Format | Test Ad Unit ID | Display Format | Aspect Ratio | Promotion Type |
| --- | --- | --- | --- | --- |
| Native ad | h8asowxwhq | Large image | 16:9 | Web page promotion |
| Native ad | k94abyn2z4 | Small image | 4:3 | App download |
| Native ad | o7dj7qsbvy | Three images | 4:3 | App re-engagement |
| Native ad | s7moc0jc6m | Video | 16:9 | App download |
