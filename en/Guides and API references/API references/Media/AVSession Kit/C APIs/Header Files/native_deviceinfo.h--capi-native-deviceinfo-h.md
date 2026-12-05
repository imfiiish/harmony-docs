---
title: "native_deviceinfo.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-deviceinfo-h
fileName: capi-native-deviceinfo-h
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:17"
---
# native_deviceinfo.h

#### Overview

Declares the definitions of playback control device information.

**File to include:** <multimedia/av_session/native_deviceinfo.h>

**Library:** libohavsession.so

**System capability:** SystemCapability.Multimedia.AVSession.Core

**Since:** 23

**Related module:** [OHAVSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [AVSession_OutputDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-outputdeviceinfo) | AVSession_OutputDeviceInfo | Defines a struct for the target device information. |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) | AVSession_DeviceInfo | Defines a struct for the device information. This instance is used to obtain more device information and its detailed properties. |

#### Functions

| Name | Description |
| --- | --- |
| [AVSession_ErrCode OH_DeviceInfo_GetAVCastCategory(AVSession_DeviceInfo *deviceInfo, AVSession_AVCastCategory *aVCastCategory)](#oh_deviceinfo_getavcastcategory) | Obtains the casting category of the target device. |
| [AVSession_ErrCode OH_DeviceInfo_GetDeviceId(AVSession_DeviceInfo *deviceInfo, char **deviceId)](#oh_deviceinfo_getdeviceid) | Obtains the device ID of the target device. |
| [AVSession_ErrCode OH_DeviceInfo_GetDeviceName(AVSession_DeviceInfo *deviceInfo, char **deviceName)](#oh_deviceinfo_getdevicename) | Obtains the name of the target device. |
| [AVSession_ErrCode OH_DeviceInfo_GetDeviceType(AVSession_DeviceInfo *deviceInfo, AVSession_DeviceType *deviceType)](#oh_deviceinfo_getdevicetype) | Obtains the type of the target device. |
| [AVSession_ErrCode OH_DeviceInfo_GetSupportedProtocols(AVSession_DeviceInfo *deviceInfo, uint32_t *deviceProtocolType)](#oh_deviceinfo_getsupportedprotocols) | Obtains the protocols supported by the target device. |

#### Function Description

#### OH_DeviceInfo_GetAVCastCategory()

```
AVSession_ErrCode OH_DeviceInfo_GetAVCastCategory(AVSession_DeviceInfo *deviceInfo, AVSession_AVCastCategory *aVCastCategory)
```

**Description**

Obtains the casting category of the target device.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) *deviceInfo | Pointer to the device information instance. |
| [AVSession_AVCastCategory](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-base-h#avsession_avcastcategory) *aVCastCategory | Output parameter, which is a pointer to the casting category. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: 1. The **deviceInfo** parameter is **nullptr**. 2. The **aVCastCategory** parameter is **nullptr**. |

#### OH_DeviceInfo_GetDeviceId()

```
AVSession_ErrCode OH_DeviceInfo_GetDeviceId(AVSession_DeviceInfo *deviceInfo, char **deviceId)
```

**Description**

Obtains the device ID of the target device.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) *deviceInfo | Pointer to the device information instance. |
| char **deviceId | Output parameter, which is a pointer to the obtained device ID in the form of a string. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: 1. The **deviceInfo** parameter is **nullptr**. 2. The **deviceId** parameter is **nullptr**. |

#### OH_DeviceInfo_GetDeviceName()

```
AVSession_ErrCode OH_DeviceInfo_GetDeviceName(AVSession_DeviceInfo *deviceInfo, char **deviceName)
```

**Description**

Obtains the name of the target device.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) *deviceInfo | Pointer to the device information instance. |
| char **deviceName | Output parameter, which is a pointer to the obtained device name in the form of a string. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: 1. The **deviceInfo** parameter is **nullptr**. 2. The **deviceName** parameter is **nullptr**. |

#### OH_DeviceInfo_GetDeviceType()

```
AVSession_ErrCode OH_DeviceInfo_GetDeviceType(AVSession_DeviceInfo *deviceInfo, AVSession_DeviceType *deviceType)
```

**Description**

Obtains the type of the target device.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) *deviceInfo | Pointer to the device information instance. |
| [AVSession_DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-base-h#avsession_devicetype) *deviceType | Output parameter, which is a pointer to the device type. For details about the enumerated values, see **AVSession_DeviceType**. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: 1. The **deviceInfo** parameter is **nullptr**. 2. The **deviceType** parameter is **nullptr**. |

#### OH_DeviceInfo_GetSupportedProtocols()

```
AVSession_ErrCode OH_DeviceInfo_GetSupportedProtocols(AVSession_DeviceInfo *deviceInfo, uint32_t *deviceProtocolType)
```

**Description**

Obtains the protocols supported by the target device.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) *deviceInfo | Pointer to the device information instance. |
| uint32_t *deviceProtocolType | Output parameter, which is a pointer to the protocol types supported by the device. The return value is the bit mask combination of the protocol types. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: 1. The **deviceInfo** parameter is **nullptr**. 2. The **deviceProtocolType** parameter is **nullptr**. |
