---
title: "@ohos.advertising.AutoAdComponent (Carousel Ad Display Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-autoadcomponent
fileName: js-apis-autoadcomponent
lang: en
section: "Guides and API references > API references > Application Services > Ads Kit > ArkTS Components"
updated: "2026-12-02 11:54:55"
---
# @ohos.advertising.AutoAdComponent (Carousel Ad Display Component)

This module provides the capability of displaying carousel ads.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { AutoAdComponent } from '@kit.AdsKit';
```

#### AutoAdComponent

```
AutoAdComponent({
  adParam: advertising.AdRequestParams,
  adOptions: advertising.AdOptions,
  displayOptions: advertising.AdDisplayOptions,
  interactionListener: advertising.AdInteractionListener
})
```

Component used to display carousel ads.

**Decorator:** @Component

**Atomic service API:** This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.Advertising.Ads

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Decorator** | Description |
| --- | --- | --- | --- | --- |
| adParam | advertising.[AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams) | Yes | - | Ad request parameters. |
| adOptions | advertising.[AdOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adoptions) | Yes | - | Ad configuration parameters. |
| displayOptions | advertising.[AdDisplayOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#addisplayoptions) | Yes | - | Ad display parameters. |
| interactionListener | advertising.[AdInteractionListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adinteractionlistener) | Yes | - | Ad status change callback. |

**Example:**

```
import { advertising, AutoAdComponent } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  // Ad request parameters.
  private adRequestParams: advertising.AdRequestParams = {
    // Ad unit ID.
    adId: 'h5xkz3mbr2',
    // Ad type.
    adType: 8,
    // Ad unit width, in vp.
    adWidth: 360,
    // Ad unit height, in vp.
    adHeight: 57
  };
  // Ad configuration parameters.
  private adOptions: advertising.AdOptions = {};
  // Ad display parameters.
  private adDisplayOptions: advertising.AdDisplayOptions = {
    // Carousel interval, in milliseconds. The value ranges from 30000 to 120000.
    refreshTime: 30000
  };
  private ratio: number = -1;

  aboutToAppear() {
    if (this.adRequestParams.adWidth && this.adRequestParams.adHeight) {
      this.ratio = this.adRequestParams.adWidth / this.adRequestParams.adHeight;
    }
  }
  
  build() {
    Column() {
      AutoAdComponent({
        adParam: this.adRequestParams,
        adOptions: this.adOptions,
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
        .aspectRatio(this.ratio)
    }
    .width('100%')
    .height('100%')
  }
}
```

**The following figure shows the preview.**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/hWZBQamFT1yvu3BREh_0AA/en-us_image_0000002800270212.png?HW-CC-KV=V1&HW-CC-Date=20261205T130633Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD209A78EBAE3F922DDC45373CFFB8613EAEE1EF076EFCC832E78ED9C8968D1E)

#### build

build(): void

Constructor used to create an **AutoAdComponent** object.

**Atomic service API:** This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.Advertising.Ads
