---
title: "@ohos.advertising.AdComponent (Ad Display Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent
fileName: js-apis-adcomponent
lang: en
section: "Guides and API references > API references > Application Services > Ads Kit > ArkTS Components"
updated: "2026-12-02 11:54:47"
---
# @ohos.advertising.AdComponent (Ad Display Component)

This module provides the capability of displaying ads, including native, roll, and splash ads.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { AdComponent } from '@kit.AdsKit';
```

#### AdComponent

```
AdComponent({
  ads: advertising.Advertisement[],
  displayOptions: advertising.AdDisplayOptions,
  interactionListener: advertising.AdInteractionListener,
  @BuilderParam adRenderer?: () => void,
  @Prop rollPlayState?: number
})
```

Ad display component, which provides the capability of displaying ads, including native, roll, and splash ads.

**Decorator:** @Component

**System capability:** SystemCapability.Advertising.Ads

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Decorator** | Description |
| --- | --- | --- | --- | --- |
| ads | advertising.[Advertisement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement#advertisement)[] | Yes | - | Array of ad objects. Note: For ads other than roll ads, only the first data record in the array will be displayed. Atomic service API: This API can be used in atomic services since API version 12. |
| displayOptions | advertising.[AdDisplayOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#addisplayoptions) | Yes | - | Ad display parameters. Atomic service API: This API can be used in atomic services since API version 12. |
| interactionListener | advertising.[AdInteractionListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adinteractionlistener) | Yes | - | Ad status change callback. Atomic service API: This API can be used in atomic services since API version 12. |
| adRenderer12+ | () => void | No | @BuilderParam | Self-rendered ad format. The use of self-rendered ad formats in your app is subject to restrictions. For details, please [consult customer service](https://developer.huawei.com/consumer/en/doc/monetize/support-0000001061434261). Atomic service API: This API can be used in atomic services since API version 20. |
| rollPlayState15+ | number | No | @Prop | Roll ad playback status provided for your app. The value **1** indicates playing and the value **2** (default value) indicates paused. Other values are invalid and cannot change the original playback status. For the roll ad display page, this parameter must be associated with an attribute decorated with **@State**. For details, please refer to the [sample code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-roll#displaying-an-ad). Atomic service API: This API can be used in atomic services since API version 20. |

To ensure that ads can be correctly displayed, this API must be used together with the ad request API. For details about the effect and usage, please refer to the integration and display of [native ads](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-native), [roll ads](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-roll), and [splash ads](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-splash).

**Example:**

```
import { AdComponent, advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  // Ad content returned by the request.
  private ads: advertising.Advertisement[] = [];
  // Ad display parameters.
  private adDisplayOptions: advertising.AdDisplayOptions = {};

  build() {
    Column() {
      AdComponent({
        ads: this.ads,
        displayOptions: this.adDisplayOptions,
        interactionListener: {
          onStatusChanged: (status: string, ad: advertising.Advertisement, data: string) => {
            switch (status) {
              case 'onAdOpen':
                hilog.info(0x0000, 'testTag', 'onAdOpen');
                break;
              case 'onAdClick':
                hilog.info(0x0000, 'testTag', 'onAdClick');
                break;
              case 'onAdClose':
                hilog.info(0x0000, 'testTag', 'onAdClose');
                break;
            }
          }
        }
      })
        .width('100%')
        .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

#### build

build(): void

Constructor used to create an **AdComponent** object.

**Atomic service API:** This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.Advertising.Ads
