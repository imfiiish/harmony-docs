---
title: "@ohos.advertising.AdsServiceExtensionAbility (Advertising Service Extension Ability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adsserviceextensionability
fileName: js-apis-adsserviceextensionability
lang: en
section: "Guides and API references > API references > Application Services > Ads Kit > ArkTS APIs"
updated: "2026-12-02 11:54:58"
---
# @ohos.advertising.AdsServiceExtensionAbility (Advertising Service Extension Ability)

This module provides the advertising service extension ability for device vendors, allowing them to implement their own ad request callbacks.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { RespCallback } from '@kit.AdsKit';
```

#### RespCallback

(respData: Map<string, Array<advertising.Advertisement>>): void

Ad request callback.

**System capability:** SystemCapability.Advertising.Ads

**Parameters:**

| **Parameter** | **Type** | Mandatory | Description |
| --- | --- | --- | --- |
| respData | Map<string, Array<advertising.[Advertisement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement#advertisement)>> | Yes | Callback data for ad requests. It is a mapping where the ad unit ID is used as the key, and the corresponding list of retrieved ads is stored as the value. |

**Example:**

```
import { advertising, RespCallback } from '@kit.AdsKit';

function setRespCallback(respCallback: RespCallback) {
  const respData: Map<string, Array<advertising.Advertisement>> = new Map();
  // Set the data returned by the ad request.
  // ...
  respCallback(respData);
}
```
