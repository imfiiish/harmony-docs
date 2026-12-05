---
title: "SysCap"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-syscap
fileName: js-apis-syscap
lang: en
section: "Guides and API references > API references > Common Capabilities > ArkTS API"
updated: "2026-12-02 11:53:37"
---
# SysCap

SystemCapability (SysCap) refers to a standalone feature in the operating system. Different devices support different SysCap sets. Each SysCap corresponds to one or more APIs. You can determine whether an API can be used by checking SysCap support.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### canIUse

canIUse(syscap: string): boolean

Checks whether a SysCap is supported.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| syscap | string | Yes | Name of the SysCap to check. **null** and **undefined** are not supported. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result. The value **true** means that the SysCap is supported, and **false** means the opposite. |

**Example**

```
import { geoLocationManager } from '@kit.LocationKit'
import { BusinessError } from '@kit.BasicServicesKit';

const isLocationAvailable = canIUse('SystemCapability.Location.Location.Core');
if (isLocationAvailable) {
    geoLocationManager.getCurrentLocation((err: BusinessError, location: geoLocationManager.Location) => {
        if (err) {
            console.error('err=' + JSON.stringify(err));
        }
        if (location) {
            console.info('location=' + JSON.stringify(location));
        }
    });
} else {
    console.info('Location not by this device.');
}
```
