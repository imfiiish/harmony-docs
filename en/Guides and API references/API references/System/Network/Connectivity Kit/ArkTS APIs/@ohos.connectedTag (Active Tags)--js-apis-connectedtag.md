---
title: "@ohos.connectedTag (Active Tags)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-connectedtag
fileName: js-apis-connectedtag
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > ArkTS APIs"
updated: "2026-12-02 12:02:01"
---
# @ohos.connectedTag (Active Tags)

The **connectedTag** module provides APIs for using active tags. You can use the APIs to initialize the active tag chip and read and write active tags.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The active tag capabilities are available only to system applications.

#### Modules to Import

```
import { connectedTag } from '@kit.ConnectivityKit';
```

#### connectedTag.init(deprecated)

init(): boolean

Initializes the active tag chip.

This API is supported since API version 8 and deprecated since API version 9. Use [initialize](#connectedtaginitialize9) instead.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Return value**

| **Type** | **Description** |
| --- | --- |
| boolean | **true**: The initialization is successful. **false**: The initialization fails. |

#### connectedTag.initialize9+

initialize(): void

Initializes the active tag chip. Call this API to initialize the active tag before performing reading or writing once. To initialize the active tag again, call [uninitialize](#connectedtaguninitialize9) first.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 3200101 | Connected NFC tag running state is abnormal in service. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';

try {
    console.info("connectedTag initialize");
    connectedTag.initialize();
} catch (error) {
    console.error("initialize error:" + error);
}
```

#### connectedTag.uninit(deprecated)

uninit(): boolean

Uninitializes the active tag resources.

This API is supported since API version 8 and deprecated since API version 9. Use [uninitialize](#connectedtaguninitialize9) instead.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Return value**

| **Type** | **Description** |
| --- | --- |
| boolean | **true**: The uninstallation is successful. **false**: The uninstallation fails. |

#### connectedTag.uninitialize9+

uninitialize(): void

Uninitializes the active tag resources.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 3200101 | Connected NFC tag running state is abnormal in service. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';

try {
    console.info("connectedTag uninitialize");
    connectedTag.uninitialize();
} catch (error) {
    console.error("connectedTag error: " + error);
}
```

#### connectedTag.readNdefTag(deprecated)

readNdefTag(): Promise<string>

Reads the content of an active tag. This API uses a promise to return the result.

This API is supported since API version 8 and deprecated since API version 9. Use [connectedTag.read](#connectedtagread9) instead.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Return value**

| **Type** | **Description** |
| --- | --- |
| Promise<string> | Promise used to return the content of the active tag. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';

connectedTag.readNdefTag().then((data) => {
    console.info("connectedTag readNdefTag Promise data = " + data);
}).catch((err: BusinessError)=> {
    console.error("connectedTag readNdefTag Promise err: " + err);
});
```

#### connectedTag.read9+

read(): Promise<number[]>

Reads the content of an active tag. This API uses a promise to return the result.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Return value**

| **Type** | **Description** |
| --- | --- |
| Promise<number[]> | Promise used to return the content of the active tag. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 3200101 | Connected NFC tag running state is abnormal in service. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';

connectedTag.read().then((data) => {
    console.info("connectedTag read Promise data = " + data);
}).catch((err: BusinessError)=> {
    console.error("connectedTag read Promise err: " + err);
});
```

#### connectedTag.readNdefTag(deprecated)

readNdefTag(callback: AsyncCallback<string>): void

Reads the content of this active tag. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. Use [connectedTag.read](#connectedtagread9) instead.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| callback | AsyncCallback<string> | Yes | Callback used to return the result. If the reading is successful, **data** is the content of the active tag read. Otherwise, **err** is an error object. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';

connectedTag.readNdefTag((err, data)=> {
    if (err) {
        console.error("connectedTag readNdefTag AsyncCallback err: " + err);
    } else {
        console.info("connectedTag readNdefTag AsyncCallback data: " + data);
    }
});
```

#### connectedTag.read9+

read(callback: AsyncCallback<number[]>): void

Reads the content of this active tag. This API uses an asynchronous callback to return the result.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| callback | AsyncCallback<number[]> | Yes | Callback used to return the result. If the reading is successful, **data** is the content of the active tag read. Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 3200101 | Connected NFC tag running state is abnormal in service. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';

connectedTag.read((err, data)=> {
    if (err) {
        console.error("connectedTag read AsyncCallback err: " + err);
    } else {
        console.info("connectedTag read AsyncCallback data: " + data);
    }
});
```

#### connectedTag.writeNdefTag(deprecated)

writeNdefTag(data: string): Promise<void>

Writes data to an active tag. This API uses a promise to return the result.

This API is supported since API version 8 and deprecated since API version 9. Use [connectedTag.write](#connectedtagwrite9) instead.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| data | string | Yes | Data to be written to the active tag. The maximum length is 1024 bytes. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let rawData = "010203"; // change it to be correct.
connectedTag.writeNdefTag(rawData).then(() => {
    console.info("connectedTag.writeNdefTag Promise success.");
}).catch((err: BusinessError)=> {
    console.error("connectedTag.writeNdefTag Promise err: " + err);
});
```

#### connectedTag.write9+

write(data: number[]): Promise<void>

Writes data to an active tag. This API uses a promise to return the result.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| data | number[] | Yes | Data to be written to the active tag. The value is a hexadecimal number ranging from 0x00 to 0xFF. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3200101 | Connected NFC tag running state is abnormal in service. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let rawData = [0x01, 0x02, 0x03]; // change it to be correct.
connectedTag.write(rawData).then(() => {
    console.info("connectedTag.write Promise success.");
}).catch((err: BusinessError)=> {
    console.error("connectedTag.write Promise err: " + err);
});
```

#### connectedTag.writeNdefTag(deprecated)

writeNdefTag(data: string, callback: AsyncCallback<void>): void

Writes data to this active tag. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. Use [connectedTag.write](#connectedtagwrite9) instead.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| data | string | Yes | Data to be written to the active tag. The maximum length is 1024 bytes. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If data is successfully written to the tag, **err** is **undefined**; otherwise, **err** is an error object. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';

let rawData = "010203"; // change it to be correct.
connectedTag.writeNdefTag(rawData, (err)=> {
    if (err) {
        console.error("connectedTag.writeNdefTag AsyncCallback err: " + err);
    } else {
        console.info("connectedTag.writeNdefTag AsyncCallback success.");
    }
});
```

#### connectedTag.write9+

write(data: number[], callback: AsyncCallback<void>): void

Writes data to this active tag. This API uses an asynchronous callback to return the result.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| data | number[] | Yes | Data to be written to the active tag. The value is a hexadecimal number ranging from 0x00 to 0xFF. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If data is successfully written to the tag, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3200101 | Connected NFC tag running state is abnormal in service. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';

let rawData = [0x01, 0x02, 0x03]; // change it to be correct.
connectedTag.write(rawData, (err)=> {
    if (err) {
        console.error("connectedTag.write AsyncCallback err: " + err);
    } else {
        console.info("connectedTag.write AsyncCallback success.");
    }
});
```

#### connectedTag.on('notify')

on(type: 'notify', callback: Callback<number>): void

Registers the NFC field strength state events.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. This parameter has a fixed value of **notify**. |
| callback | Callback<number> | Yes | Callback used to return the result. For details about the values indicating successful registration, see [NfcRfType](#nfcrftype). |

#### connectedTag.off('notify')

off(type: 'notify', callback?: Callback<number>): void

Unregisters the NFC field strength state events.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.ConnectedTag

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. This parameter has a fixed value of **notify**. |
| callback | Callback<number> | No | Callback used to return the field strength state. If this parameter is not specified, all callbacks associated with the specified event will be unregistered. |

**Example**

```
import { connectedTag } from '@kit.ConnectivityKit';

function nfcStatusCb(rfState: connectedTag.NfcRfType) {
    console.info("connectedTag on Callback rfState: ", rfState);
}

// Process of using an active NFC tag
async function nfcTagTestOn(): Promise<void> {
    try {
        console.info("connectedTag initialize");
        connectedTag.initialize();
    } catch (error) {
        console.error("initialize error:" + error);
    }
    // Register a callback for NFC status change events.
    connectedTag.on('notify', nfcStatusCb);
    try {
        let tag = [3, 1, 0];
        console.info("connectedTag write: tag=" + tag);
        await connectedTag.write(tag);
        let data = await connectedTag.read();
        console.info("connectedTag read: data=" + data);
    } catch (error) {
        console.error("connectedTag error: " + error);
    }
}

// Unregister the callback for NFC status change events and uninitialize the NFC tag.
async function nfcTagTestOff(): Promise<void> {
    // Unregister the callback for NFC status change events.
    connectedTag.off('notify', nfcStatusCb);
    try {
        console.info("connectedTag uninitialize");
        connectedTag.uninitialize();
    } catch (error) {
        console.error("connectedTag error: " + error);
    }
}
```

#### NfcRfType

Enumerates the NFC field strength states.

**System capability**: SystemCapability.Communication.ConnectedTag

| Name | Value | Description |
| --- | --- | --- |
| NFC_RF_LEAVE | 0 | NFC exit. |
| NFC_RF_ENTER | 1 | NFC entry. |
