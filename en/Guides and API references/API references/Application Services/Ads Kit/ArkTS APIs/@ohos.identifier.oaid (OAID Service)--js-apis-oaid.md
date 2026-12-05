---
title: "@ohos.identifier.oaid (OAID Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-oaid
fileName: js-apis-oaid
lang: en
section: "Guides and API references > API references > Application Services > Ads Kit > ArkTS APIs"
updated: "2026-12-02 11:54:55"
---
# @ohos.identifier.oaid (OAID Service)

This module provides APIs for obtaining and resetting Open Anonymous Device Identifiers (OAIDs).

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

To use the API for obtaining OAIDs, [request the ohos.permission.APP_TRACKING_CONSENT permission from users](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization). By default, the permission is enabled.

#### Modules to Import

```
import { identifier } from '@kit.AdsKit';
```

#### identifier.getOAID

getOAID(): Promise<string>

Obtains the OAID. This API uses a promise to return the result.

**Required permission:** ohos.permission.APP_TRACKING_CONSENT

**System capability:** SystemCapability.Advertising.OAID

**Returns:**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the OAID. 1. If the app has configured the **ohos.permission.APP_TRACKING_CONSENT** permission and **Activity tracking for this app** is set to **Allow**, the OAID is returned. 2. If the app has configured the **ohos.permission.APP_TRACKING_CONSENT** permission and **Activity tracking for this app** is set to **Deny**, **00000000-0000-0000-0000-000000000000** is returned. 3. If the app has not configured the **ohos.permission.APP_TRACKING_CONSENT** permission, **00000000-0000-0000-0000-000000000000** is returned. |

On HarmonyOS NEXT Developer Beta5 and earlier versions, the **Activity tracking for this app** permission was named **App tracking access**.

**Error codes:**

For details about the error codes, please refer to [OAID Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-oaid).

| Error Code | Error Message |
| --- | --- |
| 17300001 | System internal error. |

**Example:**

```
import { identifier } from '@kit.AdsKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

void identifier.getOAID().then((data: string) => {
  const oaid: string = data;
}).catch((error: BusinessError) => {
  hilog.error(0x0000, 'testTag', `Failed to get oaid. Code is ${error.code}, message is ${error.message}`);
});
```

#### identifier.getOAID

getOAID(callback: AsyncCallback<string>): void

Obtains the OAID. This API uses an asynchronous callback to return the result.

**Required permission:** ohos.permission.APP_TRACKING_CONSENT

**System capability:** SystemCapability.Advertising.OAID

**Parameters:**

| **Parameter** | **Type** | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<string> | Yes | Callback used to return the OAID. 1. If the app has configured the **ohos.permission.APP_TRACKING_CONSENT** permission and **Activity tracking for this app** is set to **Allow**, the OAID is returned. 2. If the app has configured the **ohos.permission.APP_TRACKING_CONSENT** permission and **Activity tracking for this app** is set to **Deny**, **00000000-0000-0000-0000-000000000000** is returned. 3. If the app has not configured the **ohos.permission.APP_TRACKING_CONSENT** permission, **00000000-0000-0000-0000-000000000000** is returned. |

On HarmonyOS NEXT Developer Beta5 and earlier versions, the **Activity tracking for this app** permission was named **App tracking access**.

**Error codes:**

For details about the error codes, please refer to [OAID Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-oaid).

| Error Code | Error Message |
| --- | --- |
| 17300001 | System internal error. |

**Example:**

```
import { identifier } from '@kit.AdsKit';
import { BusinessError } from '@kit.BasicServicesKit';

identifier.getOAID((err: BusinessError, data: string) => {
  if (err.code) {
    return;
  }
  const oaid: string = data;
});
```
