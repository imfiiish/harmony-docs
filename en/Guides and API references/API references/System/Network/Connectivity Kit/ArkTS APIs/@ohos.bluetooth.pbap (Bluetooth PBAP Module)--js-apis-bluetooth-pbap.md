---
title: "@ohos.bluetooth.pbap (Bluetooth PBAP Module)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-pbap
fileName: js-apis-bluetooth-pbap
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > ArkTS APIs"
updated: "2026-12-02 12:01:58"
---
# @ohos.bluetooth.pbap (Bluetooth PBAP Module)

This module implements phone book access capabilities based on the [Phone Book Access Profile (PBAP)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/terminology#pbap). It allows you to create a [PSE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/terminology#pse) server instance and obtain the connection status of the Bluetooth phonebook service between devices. This module is applicable to scenarios where the local device functions as a PSE to provide phonebook access services for external devices. It helps you quickly implement Bluetooth phonebook sharing and connection management.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { pbap } from '@kit.ConnectivityKit';
```

#### BaseProfile

type BaseProfile = baseProfile.BaseProfile

**BaseProfile** class, which provides public capabilities such as obtaining the connection status and listening for connection status changes.

**System capability**: SystemCapability.Communication.Bluetooth.Core

| Type | Description |
| --- | --- |
| [baseProfile.BaseProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-baseprofile#baseprofile) | **BaseProfile** API definition. |

#### pbap.createPbapServerProfile

createPbapServerProfile(): PbapServerProfile

Creates a [PSE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/terminology#pse) instance. Through this instance, you can use the local device as the PSE and implement functions such as obtaining the phone book service connection status between the local device and other devices. Typical use scenarios include the Bluetooth car kit accessing the phone book of a mobile phone and cross-device contacts synchronization, where the local device needs to function as the phone book server.

**System capability**: SystemCapability.Communication.Bluetooth.Core

**Return value**

| Type | Description |
| --- | --- |
| PbapServerProfile | PSE instance. - The **PbapServerProfile** class is inherited from [BaseProfile](#baseprofile). Therefore, you can use the APIs in its parent class. - The counterpart of the PSE role is the [PCE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/terminology#pce) role. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Invalid parameter. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
    let pbapServerProfile = pbap.createPbapServerProfile();
    console.info('pbapServer success');
} catch (err) {
    console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### pbap.createPbapClientProfile

createPbapClientProfile(): PbapClientProfile

Creates a [PCE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/terminology#pce) instance in the Phone Book Access Protocol. Through this instance, the local device can act as a PCE device and use the APIs provided, such as obtaining the phone book synchronization status and subscribing to phone book synchronization status change events. Typical use scenarios include an in-vehicle Bluetooth system acting as a PCE to access the phone book on a mobile device, cross-device contact synchronization, etc.

**Since:** 26.0.1

**System capability**: SystemCapability.Communication.Bluetooth.Core

**Model restriction**: This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| PbapClientProfile | PCE instance. - This class inherits from [BaseProfile](#baseprofile). Therefore, methods from its parent class can be used. - The counterpart of the PCE role is the [PSE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/terminology#pse) role. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
    let pbapClientProfile = pbap.createPbapClientProfile();
    console.info('pbapClient success');
} catch (err) {
    console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```
