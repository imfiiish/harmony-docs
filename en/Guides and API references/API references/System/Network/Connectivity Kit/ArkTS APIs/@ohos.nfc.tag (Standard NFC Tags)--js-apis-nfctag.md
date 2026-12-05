---
title: "@ohos.nfc.tag (Standard NFC Tags)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag
fileName: js-apis-nfctag
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > ArkTS APIs"
updated: "2026-12-02 12:02:04"
---
# @ohos.nfc.tag (Standard NFC Tags)

The **tag** module provides APIs for operating and managing NFC tags. The following tag read modes are available:

Background mode: The device reads the tag by using NFC without starting any application, and then searches for applications based on the tag type. If only one application is matched, the card reading page of that application will be started. If multiple applications are matched, an application selector will be started, asking the user to select an application. Background mode does not involve tag-related APIs. For details, see [nfc-tag Read/Write Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nfc-tag-access-guide#accessing-an-nfc-tag-without-starting-an-application).

Foreground mode: A foreground application has priority to read the NFC tag discovered.

1. The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.
2. For API versions earlier than 26.0.0, use canIUse("SystemCapability.Communication.NFC.Tag") and nfcController.isNfcAvailable to check whether the device supports NFC. Since API version 26.0.0, it is more accurate to determine whether a device supports NFC by calling both canIUse("SystemCapability.Communication.NFC.Tag") and nfcController.isNfcSupported. If the device does not support NFC, the application stability may be affected. For details, see NFC Tag Read/Write Development.
3. If an error is reported while importing the tag module editor, the capabilities of a specific device model may exceed the capability set defined for the default device. To use these capabilities, configure a custom SysCap by following instructions in SystemCapability.

#### **Modules to Import**

```
import { tag } from '@kit.ConnectivityKit';
```

#### **Example of tag.TagInfo**

Before a card with tags is read or written, **[TagInfo](#taginfo)** must be obtained to determine the tag technologies supported by the card. In this way, the application can invoke the correct API to communicate with the card.

```
import { tag } from '@kit.ConnectivityKit';
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';

export default class EntryAbility extends UIAbility {
    onCreate(want : Want, launchParam: AbilityConstant.LaunchParam) {
        // Add other function code.

        // Initialize the want that contains the found tag by using the NFC service.
        let tagInfo : tag.TagInfo | null = null;
        try {
            tagInfo = tag.getTagInfo(want);
        } catch (error) {
            console.error("tag.getTagInfo catch error: " + error);
        }
        if (tagInfo == null) {
            console.error("no TagInfo to be created, ignore it.");
            return;
        }

        // Obtain the list of technologies that can be used for discovering tags.
        let isNfcATag =  false;
        let isIsoDepTag =  false;
        for (let i = 0; i < tagInfo.technology.length; i++) {
            if (tagInfo.technology[i] == tag.NFC_A) {
                isNfcATag = true;
            }
            if (tagInfo.technology[i] == tag.ISO_DEP) {
                isIsoDepTag = true;
            }
        // Check for other technologies, for example, NFC_B, NFC_F, NFC_V, NDEF, MIFARE_CLASSIC, MIFARE_ULTRALIGHT, and NDEF_FORMATABLE.
        }

        // Use NFC-A APIs to access the discovered tags.
        if (isNfcATag) {
            let nfcA : tag.NfcATag | null = null;
            try {
                nfcA = tag.getNfcA(tagInfo);
            } catch (error) {
                console.error("tag.getNfcA catch error: " + error);
            }
            // Code for reading or writing the discovered tag.
        }

        // Use IsoDep APIs to access the discovered tags.
        if (isIsoDepTag) {
            let isoDep : tag.IsoDepTag | null = null;
            try {
                isoDep = tag.getIsoDep(tagInfo);
            } catch (error) {
                console.error("tag.getIsoDep catch error: " + error);
            }
            // Code for reading or writing the discovered tag.
        }
        // Use the same code to process other NFC tags, including NfcA, NfcB, NfcF, NfcV, Ndef, MifareClassic, MifareUL, and NdefFormatable.
    }
}
```

#### tag.getNfcATag(deprecated)

getNfcATag(tagInfo: [TagInfo](#taginfo)): [NfcATag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcatag)

Obtains an **NfcATag** object, which allows access to the tags that use the NFC-A technology.

This API is supported since API version 7 and deprecated since API version 9. Use [tag.getNfcA](#taggetnfca9) instead.

**System capability**: SystemCapability.Communication.NFC.Tag

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcATag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcatag) | **NfcATag** object obtained. |

#### tag.getNfcA9+

getNfcA(tagInfo: [TagInfo](#taginfo)): [NfcATag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcatag)

Obtains an **NfcATag** object, which allows access to the tags that use the NFC-A technology.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcATag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcatag) | **NfcATag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getNfcBTag(deprecated)

getNfcBTag(tagInfo: [TagInfo](#taginfo)): [NfcBTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcbtag)

Obtains an **NfcBTag** object, which allows access to the tags that use the NFC-B technology.

This API is supported since API version 7 and deprecated since API version 9. Use [tag.getNfcB](#taggetnfcb9) instead.

**System capability**: SystemCapability.Communication.NFC.Tag

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcBTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcbtag) | **NfcBTag** object obtained. |

#### tag.getNfcB9+

getNfcB(tagInfo: [TagInfo](#taginfo)): [NfcBTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcbtag)

Obtains an **NfcBTag** object, which allows access to the tags that use the NFC-B technology.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcBTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcbtag) | **NfcBTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getNfcFTag(deprecated)

getNfcFTag(tagInfo: [TagInfo](#taginfo)): [NfcFTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcftag)

Obtains an **NfcFTag** object, which allows access to the tags that use the NFC-F technology.

This API is supported since API version 7 and deprecated since API version 9. Use [tag.getNfcF](#taggetnfcf9) instead.

**System capability**: SystemCapability.Communication.NFC.Tag

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcFTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcftag) | **NfcFTag** object obtained. |

#### tag.getNfcF9+

getNfcF(tagInfo: [TagInfo](#taginfo)): [NfcFTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcftag)

Obtains an **NfcFTag** object, which allows access to the tags that use the NFC-F technology.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcFTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcftag) | **NfcFTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getNfcVTag(deprecated)

getNfcVTag(tagInfo: [TagInfo](#taginfo)): [NfcVTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcvtag)

Obtains an **NfcVTag** object, which allows access to the tags that use the NFC-V technology.

This API is supported since API version 7 and deprecated since API version 9. Use [tag.getNfcV](#taggetnfcv9) instead.

**System capability**: SystemCapability.Communication.NFC.Tag

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcVTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcvtag) | **NfcVTag** object obtained. |

#### tag.getNfcV9+

getNfcV(tagInfo: [TagInfo](#taginfo)): [NfcVTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcvtag)

Obtains an **NfcVTag** object, which allows access to the tags that use the NFC-V technology.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NfcVTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcvtag) | **NfcVTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getIsoDep9+

getIsoDep(tagInfo: [TagInfo](#taginfo)): [IsoDepTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#isodeptag9)

Obtains an **IsoDepTag** object, which allows access to the tags that use the IsoDep technology.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [IsoDepTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#isodeptag9) | **IsoDepTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getNdef9+

getNdef(tagInfo: [TagInfo](#taginfo)): [NdefTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndeftag9)

Obtains an **NdefTag** object, which allows access to NFC Data Exchange Format (NDEF) tags.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndeftag9) | **NdefTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getMifareClassic9+

getMifareClassic(tagInfo: [TagInfo](#taginfo)): [MifareClassicTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#mifareclassictag9)

Obtains a **MifareClassicTag** object, which allows access to the tags that use MIFARE Classic.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [MifareClassicTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#mifareclassictag9) | **MifareClassicTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getMifareUltralight9+

getMifareUltralight(tagInfo: [TagInfo](#taginfo)): [MifareUltralightTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#mifareultralighttag9)

Obtains a **MifareUltralightTag** object, which allows access to the tags that use MIFARE Ultralight.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [MifareUltralightTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#mifareultralighttag9) | **MifareUltralightTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getNdefFormatable9+

getNdefFormatable(tagInfo: [TagInfo](#taginfo)): [NdefFormatableTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefformatabletag9)

Obtains an **NdefFormatableTag** object, which allows access to the tags that are NDEF formattable.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefFormatableTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefformatabletag9) | **NdefFormatableTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getBarcodeTag18+

getBarcodeTag(tagInfo: [TagInfo](#taginfo)): [BarcodeTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#barcodetag18)

Obtains a **BarcodeTag** object, which allows access to the tags in the BarcodeTag format.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 18.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tagInfo | [TagInfo](#taginfo) | Yes | Tag information, including the tag technology type and related parameters, obtained from [tag.getTagInfo(want: Want)](#taggettaginfo9). |

**Return value**

| Type | Description |
| --- | --- |
| [BarcodeTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#barcodetag18) | **BarcodeTag** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |

#### tag.getTagInfo9+

getTagInfo(want: [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want#want)): [TagInfo](#taginfo)

Obtains **TagInfo** from **Want**, which is initialized by the NFC service and contains the attributes required by **TagInfo**.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want#want) | Yes | Data obtained from the parameters of the **onCreate** entry function when an ability is dispatched. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [TagInfo](#taginfo) | **TagInfo** object obtained. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |

#### tag.registerForegroundDispatch10+

registerForegroundDispatch(elementName: [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname), discTech: number[], callback: AsyncCallback<[TagInfo](#taginfo)>): void

Registers a listener for the NFC tag read event so that the tag can be preferentially dispatched to a foreground application. You can set the supported NFC tag technologies in **discTech**. The [TagInfo](#taginfo) read is returned through a callback. This API can be called only by an application running in the foreground. It must be used with [tag.unregisterForegroundDispatch](#tagunregisterforegrounddispatch10) in pairs. The registered callback must be unregistered before the tag reading page exits the foreground or is destroyed. This API uses an asynchronous callback to return the result.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | Yes | Information about the tag reading page of the application. It cannot be empty and must contain at least **bundleName** and **abilityName**. |
| discTech | number[] | Yes | NFC tag technologies supported by the foreground application. It cannot be empty. At least one NFC tag technology must be specified. Each number indicates the constant value of an NFC tag technology. The tag technologies are polled based on the specified value, which contains one or more of [NFC_A](#constants), [NFC_B](#constants), [NFC_F](#constants), and [NFC_V](#constants) only. |
| callback | AsyncCallback<[TagInfo](#taginfo)> | Yes | Callback used to return the tag information read. It cannot be empty. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. Supported since: 12+ |
| 3100202 | The element state is invalid. Supported since: 12+ |

**Example**

See the example of [tag.unregisterForegroundDispatch](#tagunregisterforegrounddispatch10).

#### tag.unregisterForegroundDispatch10+

unregisterForegroundDispatch(elementName: [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname)): void

Unregisters the listener for the NFC tag read event. If the listener is unregistered, the NFC tag discovered will not be dispatched to foreground applications. The registered callback must be unregistered before the tag reading page exits the foreground or is destroyed.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | Yes | Information about the tag reading page of the application. It cannot be empty and must contain at least **bundleName** and **abilityName**. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. Supported since: 12+ |

**Example**

```
import { tag } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { AbilityConstant, UIAbility, Want, bundleManager } from '@kit.AbilityKit';

let discTech : number[] = [tag.NFC_A, tag.NFC_B]; // Specify the technology required for foreground ability.
let elementName : bundleManager.ElementName;
function foregroundCb(err : BusinessError, tagInfo : tag.TagInfo) {
    if (!err) {
        console.info("foreground callback: tag found tagInfo = ", JSON.stringify(tagInfo));
    } else {
        console.error("foreground callback err: " + err.message);
        return;
    }
  // Other operations on taginfo
}

export default class MainAbility extends UIAbility {
    OnCreate(want : Want, launchParam : AbilityConstant.LaunchParam) {
        console.info("OnCreate");
        elementName = {
            bundleName: want.bundleName as string,
            abilityName: want.abilityName as string,
            moduleName: want.moduleName as string
        }
    }

    onForeground() {
        console.info("onForeground");
        try {
            tag.registerForegroundDispatch(elementName, discTech, foregroundCb);
        } catch (e) {
            console.error("registerForegroundDispatch error: " + (e as BusinessError).message);
        }
    }

    onBackground() {
        console.info("onBackground");
        try {
            tag.unregisterForegroundDispatch(elementName);
        } catch (e) {
            console.error("unregisterForegroundDispatch error: " + (e as BusinessError).message);
        }
    }

    onWindowStageDestroy() {
        console.info("onWindowStageDestroy");
        try {
            tag.unregisterForegroundDispatch(elementName);
        } catch (e) {
            console.error("unregisterForegroundDispatch error: " + (e as BusinessError).message);
        }
    }

  // Other functions in the ability lifecycle
}
```

#### tag.on('readerMode')11+

on(type: 'readerMode', elementName: [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname), discTech: number[], callback: AsyncCallback<[TagInfo](#taginfo)>): void

Subscribes to the NFC tag read event to implement dispatch of the tag to a foreground application preferentially. The device enters the reader mode and disables card emulation. You can set the supported NFC tag technologies in **discTech**. The [TagInfo](#taginfo) read is returned through a callback. This API must be used with [tag.off](#tagoffreadermode11) in pairs. If the NFC reader mode is enabled by **tag.on**, [tag.off](#tagoffreadermode11) must be called when the application page exits the foreground or is destroyed. This API uses an asynchronous callback to return the result. This API and [tag.on](#tagonreadermodewithinterval23) are mutually exclusive.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **readerMode**. |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | Yes | Information about the tag reading page of the application. It cannot be empty and must contain at least **bundleName** and **abilityName**. |
| discTech | number[] | Yes | NFC tag technologies supported by the foreground application. It cannot be empty. At least one NFC tag technology must be specified. Each number indicates the constant value of an NFC tag technology. The tag technologies are polled based on the specified value, which contains one or more of [NFC_A](#constants), [NFC_B](#constants), [NFC_F](#constants), [NFC_V](#constants), and [SKIP_NDEF](#constants) only. |
| callback | AsyncCallback<[TagInfo](#taginfo)> | Yes | Callback used to return the tag information read. It cannot be empty. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. Supported since: 12+ |
| 3100202 | The element state is invalid. |

**Example**

See the example of [tag.off](#tagoffreadermode11).

#### tag.off('readerMode')11+

off(type: 'readerMode', elementName: [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname), callback?: AsyncCallback<[TagInfo](#taginfo)>): void

Unsubscribes from the NFC tag card read event. The device exits the reader mode and resumes card emulation. If the NFC reader mode is enabled by [tag.on](#tagonreadermode11), this API must be used when the application page exits the foreground or is destroyed.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **readerMode**. |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | Yes | Information about the tag reading page of the application. It cannot be empty and must contain at least **bundleName** and **abilityName**. |
| callback | AsyncCallback<[TagInfo](#taginfo)> | No | Callback to unregister. If this parameter is not set, this API unregisters the tag reading callback for the specified **type**. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. Supported since: 12+ |
| 3100203 | The off() API can be called only when the on() has been called. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { AbilityConstant, UIAbility, Want, bundleManager } from '@kit.AbilityKit';

let discTech : number[] = [tag.NFC_A, tag.NFC_B]; // Specify the technology required for foreground ability.
let elementName : bundleManager.ElementName;

function readerModeCb(err : BusinessError, tagInfo : tag.TagInfo) {
    if (!err) {
        console.info("offCallback: tag found tagInfo = ", JSON.stringify(tagInfo));
    } else {
        console.error("offCallback err: " + err.message);
        return;
    }
  // Other operations on taginfo
}

export default class MainAbility extends UIAbility {
    OnCreate(want : Want, launchParam : AbilityConstant.LaunchParam) {
        console.info("OnCreate");
        elementName = {
            bundleName: want.bundleName as string,
            abilityName: want.abilityName as string,
            moduleName: want.moduleName as string
        }
    }

    onForeground() {
        console.info("on start");
        try {
            tag.on('readerMode', elementName, discTech, readerModeCb);
        } catch (e) {
            console.error("tag.on error: " + (e as BusinessError).message);
        }
    }

    onBackground() {
        console.info("onBackground");
        try {
            tag.off('readerMode', elementName, readerModeCb);
        } catch (e) {
            console.error("tag.off error: " + (e as BusinessError).message);
        }
    }

    onWindowStageDestroy() {
        console.info("onWindowStageDestroy");
        try {
            tag.off('readerMode', elementName, readerModeCb);
        } catch (e) {
            console.error("tag.off error: " + (e as BusinessError).message);
        }
    }

  // Other functions in the ability lifecycle
}
```

#### tag.on('readerModeWithInterval')23+

on(type: 'readerModeWithInterval', elementName: ElementName, discTech: number[], callback: Callback<TagInfo>, interval: number): void

Subscribes to the NFC tag read event so that the tag can be preferentially dispatched to a foreground application. You can also set the interval for detecting whether a card is present. This API uses an asynchronous callback to return the result.

- The device enters the reader mode and disables card emulation.
- You can set the supported NFC tag technologies in discTech and set the interval for detecting whether a card is present. The callback returns TagInfo read.
- This API must be used with tag.off in pairs. If the NFC reader mode is enabled by tag.on, tag.off must be called when the application page exits the foreground or is destroyed.
- This API and tag.on are mutually exclusive.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 23.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **readerModeWithInterval**. |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | Yes | Information about the tag reading page of the application. It must contain at least **bundleName** and **abilityName**. |
| discTech | number[] | Yes | NFC tag technologies supported by the foreground application. At least one NFC tag technology must be specified. Each number indicates the constant value of an NFC tag technology. The tag technologies are polled based on the specified value, which contains one or more of [NFC_A](#constants), [NFC_B](#constants), [NFC_F](#constants), [NFC_V](#constants), and [SKIP_NDEF](#constants) only. |
| callback | Callback<[TagInfo](#taginfo)> | Yes | Callback used to listen for the card reader mode, which returns the tag information read. |
| interval | number | Yes | Interval for checking whether a card is present, in milliseconds. The recommended value range is 100 to 2000. If a negative value is passed, the value does not take effect. The system uses the default interval (150 ms). |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |
| 3100202 | The element state is invalid. |

**Example**

See the example of [tag.off](#tagoffreadermodewithinterval23).

#### tag.off('readerModeWithInterval')23+

off(type: 'readerModeWithInterval', elementName: ElementName, callback?: Callback<TagInfo>): void

Unsubscribes from the NFC tag card read event. The device exits the reader mode and resumes card emulation. If the NFC reader mode is enabled by [tag.on](#tagonreadermodewithinterval23), this API must be used when the application page exits the foreground or is destroyed. This API uses an asynchronous callback to return the result.

**Required permissions**: ohos.permission.NFC_TAG

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 23.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **readerModeWithInterval**. |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | Yes | Information about the tag reading page of the application. It must contain at least **bundleName** and **abilityName**. |
| callback | Callback<[TagInfo](#taginfo)> | No | Callback to unregister. If this parameter is not set, this API unregisters the tag reading callback for the specified **type**. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 3100201 | The tag running state is abnormal in the service. |
| 3100203 | The off() API can be called only when the on() has been called. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { AbilityConstant, UIAbility, Want, bundleManager } from '@kit.AbilityKit';

let discTech : number[] = [tag.NFC_A, tag.NFC_B]; // Specify the technology required for foreground ability.
let elementName : bundleManager.ElementName;
let interval : number = 200;

function readerModeCb(tagInfo: tag.TagInfo) {
    if (tagInfo == null) {
      console.error('readerModeWithInterval tagInfo is invalid');
      return;
    }
    console.info("readerModeWithInterval: tag found tagInfo = ", JSON.stringify(tagInfo));
  // Other operations on taginfo
}

export default class MainAbility extends UIAbility {
    OnCreate(want : Want, launchParam : AbilityConstant.LaunchParam) {
        console.info("OnCreate");
        elementName = {
            bundleName: want.bundleName as string,
            abilityName: want.abilityName as string,
            moduleName: want.moduleName as string
        }
    }

    onForeground() {
        console.info("on start");
        try {
            tag.on('readerModeWithInterval', elementName, discTech, readerModeCb, interval);
        } catch (e) {
            console.error("tag.on error: " + (e as BusinessError).message);
        }
    }

    onBackground() {
        console.info("onBackground");
        try {
            tag.off('readerModeWithInterval', elementName, readerModeCb);
        } catch (e) {
            console.error("tag.off error: " + (e as BusinessError).message);
        }
    }

    onWindowStageDestroy() {
        console.info("onWindowStageDestroy");
        try {
            tag.off('readerModeWithInterval', elementName, readerModeCb);
        } catch (e) {
            console.error("tag.off error: " + (e as BusinessError).message);
        }
    }

  // Other functions in the ability lifecycle
}
```

#### tag.ndef.makeUriRecord9+

makeUriRecord(uri: string): NdefRecord

Creates an NDEF record based on the specified URI.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uri | string | Yes | Data to write to the NDEF record. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefRecord](#ndefrecord9) | NDEF record created. For details, see NFCForum-TS-NDEF_1.0. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

try {
    let uri = "https://www.example.com"; // Set the correct URI.
    let ndefRecord : tag.NdefRecord = tag.ndef.makeUriRecord(uri);
    if (ndefRecord != undefined) {
        console.info("ndefMessage makeUriRecord rtdType: " + ndefRecord.rtdType);
        console.info("ndefMessage makeUriRecord payload: " + ndefRecord.payload);
    } else {
        console.error("ndefMessage makeUriRecord ndefRecord: " + ndefRecord);
    }
} catch (businessError) {
    console.error("ndefMessage makeUriRecord catch businessError: " + businessError);
}
```

#### tag.ndef.makeTextRecord9+

makeTextRecord(text: string, locale: string): NdefRecord

Creates an NDEF record based on the specified text data and language type.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text to write to the NDEF record. The length must be less than the capacity of the NFC tag to be written. |
| locale | string | Yes | Locale of the text in the record. The length must be less than the capacity of the NFC tag to be written. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefRecord](#ndefrecord9) | NDEF record created. For details, see NFCForum-TS-NDEF_1.0. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

try {
    let text = "Hello World";   // Set the text as demanded.
    let locale = "en"; // Set the expected encoding format.
    let ndefRecord : tag.NdefRecord = tag.ndef.makeTextRecord(text, locale);
    if (ndefRecord != undefined) {
        console.info("ndefMessage makeTextRecord rtdType: " + ndefRecord.rtdType);
        console.info("ndefMessage makeTextRecord payload: " + ndefRecord.payload);
    } else {
        console.error("ndefMessage makeTextRecord ndefRecord: " + ndefRecord);
    }
} catch (businessError) {
    console.error("ndefMessage makeTextRecord catch businessError: " + businessError);
}
```

#### tag.ndef.makeApplicationRecord18+

makeApplicationRecord(bundleName: string): NdefRecord

Creates an NDEF record based on the specified application bundle name.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 18.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bundleName | string | Yes | Application bundle name. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefRecord](#ndefrecord9) | NDEF record created. For details, see NFCForum-TS-NDEF_1.0. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

try {
    let bundleName: string = 'com.demo.test';
    let ndefRecord : tag.NdefRecord = tag.ndef.makeApplicationRecord(bundleName);
    if (ndefRecord != undefined) {
        console.info("ndefMessage makeApplicationRecord rtdType: " + ndefRecord.rtdType);
        console.info("ndefMessage makeApplicationRecord payload: " + ndefRecord.payload);
    } else {
        console.error("ndefMessage makeApplicationRecord ndefRecord: " + ndefRecord);
    }
} catch (businessError) {
    console.error("ndefMessage makeApplicationRecord catch businessError: " + businessError);
}
```

#### tag.ndef.makeMimeRecord9+

makeMimeRecord(mimeType: string, mimeData: number[]): NdefRecord

Creates an NDEF record based on the specified MIME data and type.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mimeType | string | Yes | MIME type that complies with RFC rules, for example, **text/plain** or **image/jpeg**. |
| mimeData | number[] | Yes | MIME data, which consists of hexadecimal numbers ranging from **0x00** to **0xFF**. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefRecord](#ndefrecord9) | NDEF record created. For details, see NFCForum-TS-NDEF_1.0. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

try {
    let mimeType = "text/plain";   // Set a correct MIME type.
    let mimeData = [0x01, 0x02, 0x03, 0x04]; // Set the correct MIME data.
    let ndefRecord : tag.NdefRecord = tag.ndef.makeMimeRecord(mimeType, mimeData);
    if (ndefRecord != undefined) {
        console.info("ndefMessage makeMimeRecord rtdType: " + ndefRecord.rtdType);
        console.info("ndefMessage makeMimeRecord payload: " + ndefRecord.payload);
    } else {
        console.error("ndefMessage makeMimeRecord ndefRecord: " + ndefRecord);
    }
} catch (businessError) {
    console.error("ndefMessage makeMimeRecord catch businessError: " + businessError);
}
```

#### tag.ndef.makeExternalRecord9+

makeExternalRecord(domainName: string, type: string, externalData: number[]): NdefRecord

Creates an NDEF record based on application-specific data.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| domainName | string | Yes | Bundle name of the application or domain name of the organization that releases the applications. |
| type | string | Yes | Type of the application data. |
| externalData | number[] | Yes | Application data, which consists of hexadecimal numbers ranging from **0x00** to **0xFF**. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefRecord](#ndefrecord9) | NDEF record created. For details, see NFCForum-TS-NDEF_1.0. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

try {
    let domainName = "ohos.nfc.application"; // Set a correct bundle name.
    let type = "test"; // Set a correct data type.
    let externalData = [0x01, 0x02, 0x03, 0x04]; // Set the correct external data.
    let ndefRecord : tag.NdefRecord = tag.ndef.makeExternalRecord(domainName, type, externalData);
    if (ndefRecord != undefined) {
        console.info("ndefMessage makeExternalRecord rtdType: " + ndefRecord.rtdType);
        console.info("ndefMessage makeExternalRecord payload: " + ndefRecord.payload);
    } else {
        console.error("ndefMessage makeExternalRecord ndefRecord: " + ndefRecord);
    }
} catch (businessError) {
    console.error("ndefMessage makeExternalRecord catch businessError: " + businessError);
}
```

#### tag.ndef.messageToBytes9+

messageToBytes(ndefMessage: [NdefMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefmessage9)): number[]

Converts an NDEF message to bytes.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| ndefMessage | [NdefMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefmessage9) | Yes | NDEF message to convert. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| number[] | NDEF message in bytes, which consists of hexadecimal numbers ranging from **0x00** to **0xFF**. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

let rawData = [0xD1, 0x01, 0x03, 0x54, 0x4E, 0x46, 0x43]; // Set the correct raw data, which is in the NDEF format.
try {
    let ndefMessage : tag.NdefMessage = tag.ndef.createNdefMessage(rawData);
    console.info("ndef createNdefMessage, ndefMessage: " + ndefMessage);
    let rawData2 : number[] = tag.ndef.messageToBytes(ndefMessage);
    console.info("ndefMessage messageToBytes rawData2: " + rawData2);
} catch (businessError) {
    console.error("ndef createNdefMessage businessError: " + businessError);
}
```

#### tag.ndef.createNdefMessage9+

createNdefMessage(data: number[]): [NdefMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefmessage9)

Creates an NDEF message from raw byte data. The data must comply with the NDEF record format. Otherwise, the NDEF record list contained in the **NdefMessage** object will be empty.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| data | number[] | Yes | Raw byte data, which consists of hexadecimal numbers ranging from **0x00** to **0xFF**. The data must comply with the NDEF record format. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefmessage9) | NDEF message created. For details, see NFCForum-TS-NDEF_1.0. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

let rawData = [0xD1, 0x01, 0x03, 0x54, 0x4E, 0x46, 0x43];  // The NDEF data must be resolvable.
try {
    let ndefMessage : tag.NdefMessage = tag.ndef.createNdefMessage(rawData);
    console.info("ndef createNdefMessage, ndefMessage: " + ndefMessage);
} catch (businessError) {
    console.error("ndef createNdefMessage businessError: " + businessError);
}
```

#### tag.ndef.createNdefMessage9+

createNdefMessage(ndefRecords: NdefRecord[]): [NdefMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefmessage9)

Creates an NDEF message from the NDEF records list.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| **Name** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| ndefRecords | [NdefRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag#ndefrecord9)[] | Yes | NDEF record list used to create the NDEF message. For details, see NFCForum-TS-NDEF_1.0. |

**Return value**

| **Type** | **Description** |
| --- | --- |
| [NdefMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefmessage9) | NDEF message created. For details, see NFCForum-TS-NDEF_1.0. |

**Error codes**

For details about the error codes, see [NFC Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nfc).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameters types. 3. Parameter verification failed. |

**Example**

```
import { tag } from '@kit.ConnectivityKit';

let uriRecord : tag.NdefRecord = tag.ndef.makeUriRecord("https://www.example.com");
let textRecord : tag.NdefRecord = tag.ndef.makeTextRecord("Hello World", "en");
let ndefRecords : tag.NdefRecord[] = [uriRecord, textRecord];
try {
    let ndefMessage : tag.NdefMessage = tag.ndef.createNdefMessage(ndefRecords);
    console.info("ndef createNdefMessage ndefMessage: " + ndefMessage);
} catch (businessError) {
    console.error("ndef createNdefMessage businessError: " + businessError);
}
```

#### TagInfo

Defines the **TagInfo** object, which provides information about the tag technologies supported by a card.

**System capability**: SystemCapability.Communication.NFC.Tag

**Required permissions**: ohos.permission.NFC_TAG

| **Name** | **Type** | **Read-Only** | **Optional** | **Description** |
| --- | --- | --- | --- | --- |
| uid9+ | number[] | No | No | Tag unique identifier (UID), which consists of hexadecimal numbers ranging from **0x00** to **0xFF**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| technology9+ | number[] | No | No | Supported tag technologies. Each number is a constant indicating the supported technology. **Atomic service API**: This API can be used in atomic services since API version 12. |
| supportedProfiles(deprecated) | number[] | No | No | Supported profiles. Note: This parameter is supported since API version 7 and deprecated since API version 9. Use **[tag.TagInfo#technology](#taginfo)** instead. |

#### NdefRecord9+

Defines an NDEF record. For details, see NFCForum-TS-NDEF_1.0.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| **Name** | **Type** | **Read-Only** | **Optional** | **Description** |
| --- | --- | --- | --- | --- |
| tnf | number | No | No | Type name field (TNF) of the NDEF record. |
| rtdType | number[] | No | No | Record type definition (RTD) of the NDEF record. It consists of hexadecimal numbers ranging from **0x00** to **0xFF**. |
| id | number[] | No | No | NDEF record ID, which consists of hexadecimal numbers ranging from **0x00** to **0xFF**. |
| payload | number[] | No | No | NDEF payload, which consists of hexadecimal numbers ranging from **0x00** to **0xFF**. |

#### Constants

Enumerates the tag technology types.

**System capability**: SystemCapability.Communication.NFC.Tag

| **Name** | **Type** | **Value** | **Description** |
| --- | --- | --- | --- |
| NFC_A | number | 1 | NFC-A (ISO 14443-3A). **Atomic service API**: This API can be used in atomic services since API version 12. |
| NFC_B | number | 2 | NFC-B (ISO 14443-3B). **Atomic service API**: This API can be used in atomic services since API version 12. |
| ISO_DEP | number | 3 | ISO-DEP (ISO 14443-4). **Atomic service API**: This API can be used in atomic services since API version 12. |
| NFC_F | number | 4 | NFC-F (JIS 6319-4). **Atomic service API**: This API can be used in atomic services since API version 12. |
| NFC_V | number | 5 | NFC-V (ISO 15693). **Atomic service API**: This API can be used in atomic services since API version 12. |
| NDEF | number | 6 | NDEF. **Atomic service API**: This API can be used in atomic services since API version 12. |
| NDEF_FORMATABLE9+ | number | 7 | NDEF formattable. **Atomic service API**: This API can be used in atomic services since API version 12. |
| MIFARE_CLASSIC | number | 8 | MIFARE Classic. **Atomic service API**: This API can be used in atomic services since API version 12. |
| MIFARE_ULTRALIGHT | number | 9 | MIFARE Ultralight. **Atomic service API**: This API can be used in atomic services since API version 12. |
| NFC_BARCODE18+ | number | 10 | BARCODE technology. **Atomic service API**: This API can be used in atomic services since API version 18. |
| SKIP_NDEF | number | 11 | Method used to skip the NDEF check. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| RTD_TEXT9+ | number[] | [0x54] | NDEF record of the text type. For details, see **NFCForum-TS-NDEF_1.0**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| RTD_URI9+ | number[] | [0x55] | NDEF record of the URI type. For details, see **NFCForum-TS-NDEF_1.0**. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### TnfType9+

Enumerates the TNF types. For details, see NFCForum-TS-NDEF_1.0.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| TNF_EMPTY | 0x0 | Empty. |
| TNF_WELL_KNOWN | 0x1 | NFC Forum Well Known Type [NFC RTD]. |
| TNF_MEDIA | 0x2 | Media-type as defined in RFC 2046 [RFC 2046]. |
| TNF_ABSOLUTE_URI | 0x3 | Absolute URI as defined in RFC 3986 [RFC 3986]. |
| TNF_EXT_APP | 0x4 | NFC Forum external type [NFC RTD]. |
| TNF_UNKNOWN | 0x5 | Unknown. |
| TNF_UNCHANGED | 0x6 | Unchanged (see section 2.3.3 in NFCForum-TS-NDEF_1.0). |

#### NfcForumType9+

Enumerates the NFC Forum tag types.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| NFC_FORUM_TYPE_1 | 1 | NFC Forum tag type 1. |
| NFC_FORUM_TYPE_2 | 2 | NFC Forum tag type 2. |
| NFC_FORUM_TYPE_3 | 3 | NFC Forum tag type 3. |
| NFC_FORUM_TYPE_4 | 4 | NFC Forum tag type 4. |
| MIFARE_CLASSIC | 101 | MIFARE Classic. |

#### MifareClassicType9+

Enumerates the MIFARE Classic tag types.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| TYPE_UNKNOWN | 0 | Unknown type. |
| TYPE_CLASSIC | 1 | MIFARE Classic. |
| TYPE_PLUS | 2 | MIFARE Plus. |
| TYPE_PRO | 3 | MIFARE Pro. |

#### MifareClassicSize9+

Enumerates the sizes of a MIFARE Classic tag.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| MC_SIZE_MINI | 320 | Each tag has 5 sectors, and each sector has 4 blocks. |
| MC_SIZE_1K | 1024 | Each tag has 16 sectors, and each sector has 4 blocks. |
| MC_SIZE_2K | 2048 | Each tag has 32 sectors, and each sector has 4 blocks. |
| MC_SIZE_4K | 4096 | Each tag has 40 sectors, and each sector has 4 blocks. |

#### MifareUltralightType9+

Enumerates the MIFARE Ultralight tag types.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| TYPE_UNKNOWN | 0 | Unknown type. |
| TYPE_ULTRALIGHT | 1 | MIFARE Ultralight. |
| TYPE_ULTRALIGHT_C | 2 | MIFARE Ultralight C. |

#### NfcATag

type NfcATag = _NfcATag

Obtains an **NfcATag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_NfcATag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcatag) | Object that implements access to NFC-A(ISO 14443-3A) properties and I/O operations on a tag. |

#### NfcBTag

type NfcBTag = _NfcBTag

Obtains an **NfcBTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_NfcBTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcbtag) | Object that implements access to NFC-B (ISO 14443-3B) properties and I/O operations on a tag. |

#### NfcFTag

type NfcFTag = _NfcFTag

Obtains an **NfcFTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_NfcFTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcftag) | Object that implements access to NFC-F(JIS 6319-4) properties and I/O operations on a tag. |

#### NfcVTag

type NfcVTag = _NfcVTag

Obtains an **NfcVTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_NfcVTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#nfcvtag) | Object that implements access to NFC-V (ISO 15693) properties and I/O operations on a tag. |

#### IsoDepTag9+

type IsoDepTag = _IsoDepTag

Obtains an **IsoDepTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_IsoDepTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#isodeptag9) | Object that implements access to ISO-DEP (ISO 14443-4) properties and I/O operations on a tag. |

#### NdefTag9+

type NdefTag = _NdefTag

Obtains an **NdefTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_NdefTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndeftag9) | Object that implements access to NDEF tags. |

#### MifareClassicTag9+

type MifareClassicTag = _MifareClassicTag

Obtains a **MifareClassicTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_MifareClassicTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#mifareclassictag9) | Object that implements access to MIFARE Classic properties and I/O operations on a tag. |

#### MifareUltralightTag9+

type MifareUltralightTag = _MifareUltralightTag;

Obtains a **MifareUltralightTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_MifareUltralightTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#mifareultralighttag9) | Object that implements access to MIFARE Ultralight properties and I/O operations on a tag. |

#### NdefFormatableTag9+

type NdefFormatableTag = _NdefFormatableTag

Obtains a **NdefFormatableTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_NdefFormatableTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefformatabletag9) | Object that implements formatting of NDEF formattable tags. |

#### BarcodeTag18+

type BarcodeTag = _BarcodeTag

Obtains a **BarcodeTag** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 18.

| Type | Description |
| --- | --- |
| [_BarcodeTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#barcodetag18) | Object that implements access to the barcode tag properties and I/O operations on a tag. |

#### NdefMessage9+

type NdefMessage = _NdefMessage

Obtains an **NdefMessage** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_NdefMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech#ndefmessage9) | Obtains all NDEF records. |

#### TagSession

type TagSession = _TagSession

Obtains a **TagSession** object.

**System capability**: SystemCapability.Communication.NFC.Tag

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [_TagSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-tagsession#tagsession) | Base class of all [NFC tag technologies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech). It provides common APIs for establishing connections and transferring data. |
