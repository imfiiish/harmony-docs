---
title: "Advertisement (Content of the Requested Ad)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement
fileName: js-apis-advertisement
lang: en
section: "Guides and API references > API references > Application Services > Ads Kit > ArkTS APIs > advertisement"
updated: "2026-12-02 11:55:08"
---
# Advertisement (Content of the Requested Ad)

This module provides the requested advertisement content.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { advertising } from '@kit.AdsKit';
```

#### Advertisement

Requested advertisement content.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| adType | number | No | No | Advertisement type. - 1: splash ad. - 3: native ad. - 7: rewarded ad. - 8: banner ad. - 12: interstitial ad. - 60: patch ad. If not specified, the native ad type is used by default. |
| uniqueId | string | No | No | Unique identifier of the advertisement. |
| rewarded | boolean | No | No | Whether the advertisement is rewarded. - true: rewarded. - false: not rewarded. |
| shown | boolean | No | No | Whether the advertisement is displayed. - true: displayed. - false: not displayed. |
| clicked | boolean | No | No | Whether the advertisement is clicked. - true: clicked. - false: not clicked. |
| rewardVerifyConfig | Map<string, string> | No | No | Server verification parameters. { customData: "test", userId: "12345" } |
| [key: string] | Object | No | Yes | Custom parameters. - **isFullScreen**: The value is of the boolean type. It specifies whether a splash ad is in full-screen mode. The value **true** means that the ad is in full-screen mode, and **false** means that the ad is in half-screen mode. - **biddingInfo**: The value is of the Object type. It is used to obtain the real-time bidding result. - **biddingInfo.price**: The value is of the number type. It is the effective cost per mille (eCPM) for this ad, which represents the revenue per 1000 impressions. - **biddingInfo.cur**: The value is of the string type. It specifies the currency of the ad price. The following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. - **biddingInfo.nurl**: The value is of the string type. It specifies the URL used by the app to report the bidding success result. - **biddingInfo.lurl**: The value is of the string type. It specifies the URL used by the app to notify Petal Ads of its bidding failure and the success of another DSP. |
