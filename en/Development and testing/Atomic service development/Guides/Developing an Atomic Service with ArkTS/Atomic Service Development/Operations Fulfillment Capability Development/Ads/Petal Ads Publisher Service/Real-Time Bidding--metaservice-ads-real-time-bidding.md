---
title: "Real-Time Bidding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/metaservice-ads-real-time-bidding
fileName: metaservice-ads-real-time-bidding
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Ads > Petal Ads Publisher Service"
updated: "2026-11-19 02:50:31"
---
# Real-Time Bidding

#### Use Cases

Real-time bidding is a process where, when a user accesses an app, creating an impression opportunity, multiple demand-side platforms (DSPs) assess the value of the impression in real time based on its context and user attributes. Each DSP then submits a bid, with the highest bidder winning the impression opportunity.

#### Constraints

This ad format supports phones, tablets, and PCs/2-in-1 devices.

For a PC/2-in-1 device, ensure that the Intelligent Promotion Service version on the device is 8.4.80.300 or later. You can check the version by going to **Settings** > **Apps & services** > **More apps**.

#### Supported Ads

- Native ads
- Rewarded ads
- Interstitial ads
- Splash ads
- Roll ads

#### API Description

| API | Description |
| --- | --- |
| [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad)(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void | Requests an ad for a single ad unit. It uses **AdRequestParams** and **AdOptions** for setting ad request parameters and **AdLoadListener** for listening for ad request callbacks. |
| [loadAdWithMultiSlots](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadadwithmultislots)(adParams: AdRequestParams[], adOptions: AdOptions, listener: MultiSlotsAdLoadListener): void | Requests ads for multiple ad units. It uses **AdRequestParams[]** and **AdOptions** for setting ad request parameters and **MultiSlotsAdLoadListener** for listening for ad request callbacks. |

#### Development Procedure

#### Adding Bidding Parameters

Add real-time bidding parameters to [AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams).

The following table lists the key parameters for real-time bidding.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tMax | number | No | Maximum transaction timeout interval (including the network delay), in milliseconds. |
| cur | string | No | Currency supported by the bidding request. If there are multiple currencies, separate them with a comma (,). The following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. If this parameter is left empty, **CNY** is used by default. |
| bidFloor | number | No | Bid floor of the ad unit. The following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. If this parameter is left empty, **CNY** is used by default. |
| bidFloorCur | string | No | Currency used for the bid floor of the ad unit. If **bidFloor** is not empty, **bidFloorCur** cannot be empty, either. Currently, only one of the following five currencies is supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. If this parameter is left empty, **CNY** is used by default. |
| bpkgName | string | No | Package names of apps blocked from being advertised. If there are multiple package names, separate them with a comma (,). |

The sample code is as follows:

```
import { advertising } from '@kit.AdsKit';

const adRequestParams: advertising.AdRequestParams = {
  // 'h8asowxwhq' is a dedicated test ad unit ID with no bidding information. Before releasing your app, replace the test ad unit ID with the formal one.
  adId: 'h8asowxwhq',
  // Ad type.
  adType: 3,
  // Maximum transaction timeout interval.
  tMax: 100,
  // Currency supported by the bidding request. If there are multiple currencies, separate them with a comma (,).
  cur: 'CNY',
  // Bid floor of the ad unit.
  bidFloor: 6.66,
  // Currency used for the bid floor of the ad unit.
  bidFloorCur: 'CNY',
  // Package names of apps blocked from being advertised. If there are multiple package names, separate them with a comma (,).
  bpkgName: 'com.huawei.baidu,com.huawei.music'
};
```

#### Processing the Bidding Result

After a successful ad request, process the real-time bidding result returned in [Advertisement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement#advertisement).biddingInfo within the callback AdLoadListener.[onAdLoadSuccess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#onadloadsuccess) or MultiSlotsAdLoadListener.[onAdLoadSuccess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#onadloadsuccess).

The following table describes the real-time bidding result information.

To report the bidding result, you need to request the Internet permission [ohos.permission.INTERNET](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all#ohospermissioninternet). For details about how to request the permission, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-development-preparation).

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| price | number | Yes | Effective cost per mille (eCPM) for this ad, which represents the revenue per 1000 impressions. The following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. |
| cur | string | Yes | Currency of the ad price. The following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. |
| nurl | string | Yes | URL used by the app to report the bidding success result. |
| lurl | string | Yes | URL used by the app to report the bidding failure result. |

- If Petal Ads wins, replace the macro value in **nurl** and report the bidding success result.
  The following table describes the macros.
  | Macro | Description |
  | --- | --- |
  | SECOND_PRICE | Highest bid of other DSPs when Petal Ads wins. Example: **3.6** |
  | AUCTION_CURRENCY | Price currency. The following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. |
- If Petal Ads loses, replace the macro value in **lurl** and report the bidding failure result.
  The following table describes the macros.
  | Macro | Description |
  | --- | --- |
  | AUCTION_PRICE | Highest bid of other DSPs when Petal Ads loses. Example: **3.6** |
  | AUCTION_LOSS | Bidding result. If the ad does not enter the auction, a callback is still necessary. Replace the macro value with the specific result code. Enumerated values: **102**: Bidding failed. **103**: Filtered by bid floor. **104**: Filtered by package name. **105**: Filtered for other reasons. **4005**: No response is returned due to timeout. |
  | AUCTION_CURRENCY | Price currency. The following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. |
  | AUCTION_APP_PKG | Package name of the app promoted by the winning DSP when Petal Ads loses. |
  | AUCTION_APP_NAME | Name of the app promoted by the winning DSP when Petal Ads loses. |
  | AUCTION_CP_ID | ID of the winning DSP when Petal Ads loses. **1**: Tencent Ads **2**: Pangle **3**: Baidu Union **4**: Kuaishou Union **5**: iQIYI **6**: Alibaba **7**: vivo **8**: OPPO **9**: Xiaomi **10**: JD **11**: Pinduoduo **100**: others |

The sample code is as follows:

```
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { rcp } from '@kit.RemoteCommunicationKit';

interface BiddingInfo {
  // eCPM for this ad, which represents the revenue per 1000 impressions.
  price: number;

  // Currency of the ad price.
  cur: string;

  // URL used by the app to report the bidding success result.
  nurl: string;

  // URL used by the app to report the bidding failure result.
  lurl: string;
}

const adLoaderListener: advertising.AdLoadListener = {
  // Called when the ad request fails.
  onAdLoadFailure: (errorCode: number, errorMsg: string) => {
    hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
  },
  // Called when the ad request is successful.
  onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
    hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
    // Expected bid floor.
    const bidFloor: number = 6;
    const biddingSuccessAds: Array<advertising.Advertisement> = [];
    for (const ad of ads) {
      const biddingInfo: BiddingInfo = ad.biddingInfo as BiddingInfo;
      if (!biddingInfo) {
        continue;
      }
      if (biddingInfo.cur === 'CNY' && biddingInfo.price >= bidFloor) {
        hilog.info(0x0000, 'testTag', 'Petal Ads wins.');
        if (biddingInfo.nurl) {
          const url: string = biddingInfo.nurl
            // Highest bid of other DSPs when Petal Ads wins.
            .replace('SECOND_PRICE', '3.6')
            // Price currency.
            .replace('AUCTION_CURRENCY', 'CNY');
          void sendBiddingResult(url).catch((error: BusinessError) => {
            hilog.error(0x0000, 'testTag',
              `Failed to sendBiddingResult. Code is ${error.code}, message is ${error.message}`);
          });
        }
        biddingSuccessAds.push(ad);
      } else {
        hilog.info(0x0000, 'testTag', 'Petal Ads loses.');
        if (biddingInfo.lurl) {
          const url: string = biddingInfo.lurl
            // Highest bid of other DSPs when Petal Ads loses.
            .replace('AUCTION_PRICE', '3.6')
            // Bidding result.
            .replace('AUCTION_LOSS', '102')
            // Price currency.
            .replace('AUCTION_CURRENCY', 'CNY')
            // Package name of the app promoted by the winning DSP when Petal Ads loses.
            .replace('AUCTION_APP_PKG', 'com.huawei.music')
            // Name of the app promoted by the winning DSP when Petal Ads loses.
            .replace('AUCTION_APP_NAME', 'music')
            // ID of the winning DSP when Petal Ads loses.
            .replace('AUCTION_CP_ID', '100')
          void sendBiddingResult(url).catch((error: BusinessError) => {
            hilog.error(0x0000, 'testTag',
              `Failed to sendBiddingResult. Code is ${error.code}, message is ${error.message}`);
          });
        }
      }
    }
    // ... The logic of displaying ads is omitted.
  }
};

async function sendBiddingResult(url: string): Promise<void> {
  let session: rcp.Session | undefined = undefined;
  try {
    session = rcp.createSession();
    await session.get(url);
  } catch (e) {
    hilog.error(0x0000, 'testTag', `Failed to send bidding result. Code is ${e.code}, message is ${e.message}`);
  } finally {
    session?.close();
  }
}
```
