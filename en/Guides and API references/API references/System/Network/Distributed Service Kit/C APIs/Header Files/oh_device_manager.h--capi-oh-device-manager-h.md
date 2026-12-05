---
title: "oh_device_manager.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-h
fileName: capi-oh-device-manager-h
lang: en
section: "Guides and API references > API references > System > Network > Distributed Service Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:07"
---
# oh_device_manager.h

#### Overview

Provides APIs to obtain information about trusted devices and local devices.

**File to include**: <distributedhardware/device_manager/oh_device_manager.h>

**Library**: libdevicemanager_ndk.so

**System capability**: SystemCapability.DistributedHardware.DeviceManager

**Since**: 20

**Related module**: [DeviceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-devicemanager)

#### Summary

#### Function

| Name | Description |
| --- | --- |
| [int32_t OH_DeviceManager_GetLocalDeviceName(char **localDeviceName, unsigned int &len)](#oh_devicemanager_getlocaldevicename) | Obtains the display name of the local device. The device display name involves user privacy. You need to provide a privacy statement to declare the purpose of the device display name. |
| [int32_t OH_DeviceManager_GetLocalDeviceNameC(char **localDeviceName, unsigned int *len)](#oh_devicemanager_getlocaldevicenamec) | Obtains the local device display name. The device display name involves the user's privacy data. The app is required to provide a privacy statement to declare the purpose of the device display name. |

#### Function Description

#### OH_DeviceManager_GetLocalDeviceName()

```
int32_t OH_DeviceManager_GetLocalDeviceName(char **localDeviceName, unsigned int &len)
```

**Description**

Obtains the local device display name.

The device display name involves the user's privacy data. The app is required to provide a privacy statement to declare the purpose of the device display name.

**Required permissions**: ohos.permission.READ_LOCAL_DEVICE_NAME

**Since**: 20

**Deprecated since:** 26.0.0

**Substitute API:** [OH_DeviceManager_GetLocalDeviceNameC()](#oh_devicemanager_getlocaldevicenamec)

**Parameters**

| Parameter | Description |
| --- | --- |
| char **localDeviceName | Pointer to the name string of the local device display name. You need to manually release the space resources after use. If the app has the **ohos.permission.READ_LOCAL_DEVICE_NAME** permission, the device display name is returned; otherwise, the default device name is returned. |
| unsigned int &len | Length of the name string of the local device display name, in bytes. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | Result code. For details about the error codes, see [DeviceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode). Returns [ERR_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if the operation is successful. Returns [DM_ERR_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if the function fails to execute. Returns [DM_ERR_OBTAIN_SERVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if the device management service fails to be obtained. Returns [DM_ERR_OBTAIN_BUNDLE_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if **bundleName** fails to be obtained. Returns [ERR_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if the parameter **localDeviceName** is a null pointer or *localDeviceName is a non-null pointer. |

#### OH_DeviceManager_GetLocalDeviceNameC()

```
int32_t OH_DeviceManager_GetLocalDeviceNameC(char **localDeviceName, unsigned int *len)
```

**Description**

Obtains the local device display name.

The device display name involves the user's privacy data. The app is required to provide a privacy statement to declare the purpose of the device display name.

**Required permissions**: ohos.permission.READ_LOCAL_DEVICE_NAME

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| char **localDeviceName | Pointer to the name string of the local device display name. You need to manually release the space resources after use. If the app has the **ohos.permission.READ_LOCAL_DEVICE_NAME** permission, the device display name is returned; otherwise, the default device name is returned. |
| unsigned int *len | Pointer to the address of the length of the local device display name string. You need to manually release the space resources after use. Unit: byte. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | Result code. For details about the error codes, see [DeviceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode). Returns [ERR_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if the operation is successful. Returns [DM_ERR_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if the function fails to execute. Returns [DM_ERR_OBTAIN_SERVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if obtaining the device management service fails. Returns [DM_ERR_OBTAIN_BUNDLE_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if **bundleName** fails to be obtained. Returns [ERR_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-device-manager-err-code-h#devicemanager_errorcode) if the parameter **localDeviceName** is a null pointer, *localDeviceName is a non-null pointer, or **len** is a null pointer. |
