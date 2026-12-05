---
title: "Interstitial Ads"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-interstitial
fileName: ads-publisher-service-interstitial
lang: en
section: "Guides and API references > Guides > Application Services > Ads Kit > Petal Ads Publisher Service"
updated: "2026-12-02 11:49:12"
---
# Interstitial Ads

#### Use Cases

Interstitial ads appear in either full or half screen when an app is launched, paused, or closed. They are cleverly timed to not disrupt the user's regular interaction with the app. Due to their large size, they offer excellent visibility and exposure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/q9GDv_GBSMGEaM8uIouJNw/en-us_image_0000002828670107.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=31C414D5D9516FF228D2460633DAB62C51526206E476B9EA53A7E04BA2F59808)

#### Constraints

This ad format supports phones, tablets, and PCs/2-in-1 devices.

For a PC/2-in-1 device, ensure that the Intelligent Promotion Service version on the device is 8.4.80.300 or later. You can check the version by going to **Settings** > **Apps & services** > **More apps**.

#### API Description

| API | Description |
| --- | --- |
| [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad)(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void | Requests an ad for a single ad unit. It uses **AdRequestParams** and **AdOptions** for setting ad request parameters and **AdLoadListener** for listening for ad request callbacks. |
| [showAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#advertisingshowad)(ad: Advertisement, options: AdDisplayOptions, context?: common.UIAbilityContext): void | Displays ads. It uses **AdDisplayOptions** to set ad display parameters. Note: To ensure that ads can be correctly displayed, this API must be used together with the ad request API. |

#### Development Procedure

#### Requesting an Ad

1. Import required modules.
  ```
  import { abilityAccessCtrl, common, PermissionRequestResult } from '@kit.AbilityKit';
  import { advertising, identifier } from '@kit.AdsKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Obtain the OAID.
  To push ads to users more precisely, add the **oaid** attribute to [AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams).
  Follow the [description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/oaid-service) to obtain the OAID.
  When using the test ad unit provided in the following example, you must obtain the OAID.
3. Request an ad for a single ad unit.
  Create an **AdLoader** object, use the [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad) method of **AdLoader** to request the ad, and use [AdLoadListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adloadlistener) to track the ad loading status.
  The following table describes the key parameters for requesting an ad.
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | adType | number | No | Type of the requested ad. The value is **12** for interstitial ads. If this parameter is left empty, the native ad type is used by default. |
  | adId | string | Yes | Ad unit ID. - For ad debugging purposes, you can use the test ad unit ID **v1rknehtfa**. - For official ad delivery, you need to apply for a formal ad unit ID. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, and sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846). |
  | oaid | string | No | OAID, which is used for personalized ad delivery. If this parameter is left empty, personalized ads cannot be obtained. |
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    build() {
      Column() {
        Button('LoadAd')
          .onClick(async () => {
            await this.loadAd();
          })
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
    }
  
    private async loadAd(): Promise<void> {
      // Ad request callback listener.
      const adLoadListener: advertising.AdLoadListener = {
        onAdLoadFailure: (errorCode: number, errorMsg: string) => {
          hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
        },
        onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
          hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
          // ...
        }
      };
      // Ad request parameters.
      const adRequestParams: advertising.AdRequestParams = {
        // 'v1rknehtfa' is a dedicated test ad unit ID. Before releasing your app, replace the test ad unit ID with the formal one.
        adId: 'v1rknehtfa',
        // Interstitial ad.
        adType: 12,
        // OAID.
        oaid: await requestOAID(this.context)
      };
      // Ad configuration parameters, which can be set based on the project requirements.
      const adOptions: advertising.AdOptions = {};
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

#### Subscribing to an Event

1. Import required modules.
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Subscribe to an event.
  Subscribe to the **com.huawei.hms.pps.action.PPS_INTERSTITIAL_STATUS_CHANGED** event to track changes on the interstitial ad page.
  After subscribing to the common event, you can obtain the status changes of the interstitial ad page from **parameters** of [CommonEventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventdata) using **interstitial_ad_status** as the key.
  The following table describes the involved page status changes.
  | Page Status Change | Description |
  | --- | --- |
  | onAdOpen | An ad is opened. |
  | onAdClick | An ad is clicked. |
  | onAdClose | An ad is closed. |
  | onVideoPlayBegin | The ad video playback starts. |
  | onVideoPlayEnd | The ad video playback ends. |
  The sample code is as follows:
  ```
  const KEY_INTERSTITIAL_STATUS = 'interstitial_ad_status';
  
  export class InterstitialAdStatusHandler {
    // Used to save the created subscriber object for subsequent subscription and unsubscription.
    private subscriber: commonEventManager.CommonEventSubscriber | null = null;
  
    // Subscription method, which must be called each time before an ad is displayed.
    public registerPPSReceiver(): void {
      if (this.subscriber) {
        this.unRegisterPPSReceiver();
      }
      // Subscriber information.
      const subscribeInfo: commonEventManager.CommonEventSubscribeInfo = {
        events: ['com.huawei.hms.pps.action.PPS_INTERSTITIAL_STATUS_CHANGED'],
        // Setting publisherBundleName to com.huawei.hms.adsservice indicates that the subscriber accepts and processes only events from this specific package.
        // If publisherBundleName is not explicitly declared, the subscriber may receive forged events from other package names, resulting in security issues or misleading.
        publisherBundleName: 'com.huawei.hms.adsservice'
      };
      // Callback for subscriber creation.
      commonEventManager.createSubscriber(subscribeInfo,
        (err: BusinessError, commonEventSubscriber: commonEventManager.CommonEventSubscriber) => {
          if (err) {
            hilog.error(0x0000, 'testTag', `Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
            return;
          }
          hilog.info(0x0000, 'testTag', 'Succeeded in creating subscriber');
          this.subscriber = commonEventSubscriber;
          // Callback for common event subscription.
          commonEventManager.subscribe(this.subscriber,
            (err: BusinessError, commonEventData: commonEventManager.CommonEventData) => {
              if (err) {
                hilog.error(0x0000, 'testTag', `Failed to subscribe. Code is ${err.code}, message is ${err.message}`);
              } else {
                // The subscriber receives the common event.
                hilog.info(0x0000, 'testTag', 'Succeeded in subscribing data');
                // Obtain the status change of the interstitial ad page.
                const status: string = commonEventData?.parameters?.[KEY_INTERSTITIAL_STATUS];
                switch (status) {
                  case 'onAdOpen':
                    hilog.info(0x0000, 'testTag', 'Status is onAdOpen');
                    break;
                  case 'onAdClick':
                    hilog.info(0x0000, 'testTag', 'Status is onAdClick');
                    break;
                  case 'onAdClose':
                    hilog.info(0x0000, 'testTag', 'Status is onAdClose');
                    this.unRegisterPPSReceiver();
                    break;
                  case 'onVideoPlayBegin':
                    hilog.info(0x0000, 'testTag', 'Status is onVideoPlayBegin');
                    break;
                  case 'onVideoPlayEnd':
                    hilog.info(0x0000, 'testTag', 'Status is onVideoPlayEnd');
                    break;
                  default:
                    break;
                }
              }
            });
        });
    }
  
    // Cancel the subscription.
    public unRegisterPPSReceiver(): void {
      commonEventManager.unsubscribe(this.subscriber, (err: BusinessError) => {
        if (err) {
          hilog.error(0x0000, 'testTag', `Failed to unsubscribe. Code is ${err.code}, message is ${err.message}`);
        } else {
          hilog.info(0x0000, 'testTag', 'Succeeded in unsubscribing');
          this.subscriber = null;
        }
      });
    }
  }
  ```

#### Displaying an Ad

1. Import required modules.
  ```
  import { abilityAccessCtrl, common, PermissionRequestResult } from '@kit.AbilityKit';
  import { advertising, identifier } from '@kit.AdsKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { InterstitialAdStatusHandler } from './InterstitialAdStatusHandler';
  ```
2. Display the ad.
  Call the [showAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#advertisingshowad) method to display an ad. The **ads** parameter indicates the ad information returned from the [ad request](#requesting-an-ad). Before displaying an ad, register a listener defined in [event subscription](#subscribing-to-an-event).
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    build() {
      // ...
    }
  
    private async loadAd(): Promise<void> {
      // Ad request callback listener.
      const adLoadListener: advertising.AdLoadListener = {
        onAdLoadFailure: (errorCode: number, errorMsg: string) => {
          hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
        },
        onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
          hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
          try {
            // Register an interstitial ad status listener.
            new InterstitialAdStatusHandler().registerPPSReceiver();
            // Ad display parameters, which can be set based on the project requirements.
            const adDisplayOptions: advertising.AdDisplayOptions = {
              // Whether to mute the ad.
              mute: true
            };
            // Here, ads[0] refers to the first ad that has been obtained. You can choose the ad to display based on the project requirements.
            advertising.showAd(ads[0], adDisplayOptions, this.context);
          } catch (e) {
            hilog.error(0x0000, 'testTag', `Failed to show ad. Code is ${e.code}, message is ${e.message}`);
          }
        }
      };
      // ...
    }
  }
  ```

#### Testing an Interstitial Ad

When testing interstitial ads, use the dedicated test ad unit IDs to load test ads. This avoids invalid ad clicks during the test. Test ad unit IDs are used only for function debugging and cannot be used for ad monetization. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit, and replace the test ad unit ID with the formal one. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846).

The following table lists the dedicated ad unit IDs for interstitial ad testing.

| Ad Format | Test Ad Unit ID | Display Format | Aspect Ratio | Promotion Type |
| --- | --- | --- | --- | --- |
| Interstitial ad | p540739a8w | Image | 16:9 | Web page promotion |
| Interstitial ad | v1rknehtfa | Video | 9:16 | Atomic service promotion |
