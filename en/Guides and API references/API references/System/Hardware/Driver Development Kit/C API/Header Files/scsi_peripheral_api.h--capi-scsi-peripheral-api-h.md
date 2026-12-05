---
title: "scsi_peripheral_api.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-api-h
fileName: capi-scsi-peripheral-api-h
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Header Files"
updated: "2026-12-02 12:02:28"
---
# scsi_peripheral_api.h

#### Overview

Declares the SCSI Peripheral DDK interfaces for accessing SCSI devices on the host side. This module is based on the SCSI protocol standard and provides SCSI device access capabilities through the DDK driver service.

**File to include**: <scsi_peripheral/scsi_peripheral_api.h>

**Library**: libscsi.z.so

**System capability**: SystemCapability.Driver.SCSI.Extension

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

#### Summary

#### Function

| Name | Description |
| --- | --- |
| [int32_t OH_ScsiPeripheral_Init(void)](#oh_scsiperipheral_init) | Initializes the SCSI Peripheral DDK. This method must be called before any other SCSI Peripheral DDK method. After use, OH_ScsiPeripheral_Release must be called to release resources; otherwise, a resource leak will occur. |
| [int32_t OH_ScsiPeripheral_Release(void)](#oh_scsiperipheral_release) | Releases the SCSI Peripheral DDK. You must first initialize it through OH_ScsiPeripheral_Init, and release it after the SCSI Peripheral DDK methods are no longer used, to avoid a resource leak. |
| [int32_t OH_ScsiPeripheral_Open(uint64_t deviceId, uint8_t interfaceIndex, ScsiPeripheral_Device **dev)](#oh_scsiperipheral_open) | Opens the SCSI device specified by deviceId and interfaceIndex. The deviceId can be obtained by shifting the bus number of the USB device left by 32 bits and then performing a bitwise OR operation with its device address. interfaceIndex is the index of the USB interface to be opened. After the device is used, OH_ScsiPeripheral_Close must be called to close the device and release resources; otherwise, a resource leak will occur. |
| [int32_t OH_ScsiPeripheral_Close(ScsiPeripheral_Device **dev)](#oh_scsiperipheral_close) | Closes the SCSI device, releases the device handle resource, and invalidates it. This method is used in pair with OH_ScsiPeripheral_Open. After the device is used, this method must be called to close the device and release resources; otherwise, a resource leak will occur. |
| [int32_t OH_ScsiPeripheral_TestUnitReady(ScsiPeripheral_Device *dev, ScsiPeripheral_TestUnitReadyRequest *request, ScsiPeripheral_Response *response)](#oh_scsiperipheral_testunitready) | Checks whether the logical unit is ready (a logical unit is an independently addressable I/O operation entity in a SCSI device). |
| [int32_t OH_ScsiPeripheral_Inquiry(ScsiPeripheral_Device *dev, ScsiPeripheral_InquiryRequest *request, ScsiPeripheral_InquiryInfo *inquiryInfo, ScsiPeripheral_Response *response)](#oh_scsiperipheral_inquiry) | Queries the basic information of the SCSI device. |
| [int32_t OH_ScsiPeripheral_ReadCapacity10(ScsiPeripheral_Device *dev, ScsiPeripheral_ReadCapacityRequest *request, ScsiPeripheral_CapacityInfo *capacityInfo, ScsiPeripheral_Response *response)](#oh_scsiperipheral_readcapacity10) | Obtains the capacity information of the SCSI device. |
| [int32_t OH_ScsiPeripheral_RequestSense(ScsiPeripheral_Device *dev, ScsiPeripheral_RequestSenseRequest *request, ScsiPeripheral_Response *response)](#oh_scsiperipheral_requestsense) | Obtains the sense data (information returned by the SCSI device to the host, used to report the device status, error information, and diagnostic information). |
| [int32_t OH_ScsiPeripheral_Read10(ScsiPeripheral_Device *dev, ScsiPeripheral_IORequest *request, ScsiPeripheral_Response *response)](#oh_scsiperipheral_read10) | Reads data from the specified logical block. |
| [int32_t OH_ScsiPeripheral_Write10(ScsiPeripheral_Device *dev, ScsiPeripheral_IORequest *request, ScsiPeripheral_Response *response)](#oh_scsiperipheral_write10) | Writes data to the specified logical block of the device. |
| [int32_t OH_ScsiPeripheral_Verify10(ScsiPeripheral_Device *dev, ScsiPeripheral_VerifyRequest *request, ScsiPeripheral_Response *response)](#oh_scsiperipheral_verify10) | Verifies the specified logical block. |
| [int32_t OH_ScsiPeripheral_SendRequestByCdb(ScsiPeripheral_Device *dev, ScsiPeripheral_Request *request, ScsiPeripheral_Response *response)](#oh_scsiperipheral_sendrequestbycdb) | Sends a SCSI command in the form of a CDB (Command Descriptor Block). |
| [int32_t OH_ScsiPeripheral_CreateDeviceMemMap(ScsiPeripheral_Device *dev, size_t size, ScsiPeripheral_DeviceMemMap **devMmap)](#oh_scsiperipheral_createdevicememmap) | Creates a buffer. After the buffer is used, call [OH_ScsiPeripheral_DestroyDeviceMemMap()](#oh_scsiperipheral_destroydevicememmap) to destroy the buffer; otherwise, a resource leak will occur. |
| [int32_t OH_ScsiPeripheral_DestroyDeviceMemMap(ScsiPeripheral_DeviceMemMap *devMmap)](#oh_scsiperipheral_destroydevicememmap) | Destroys a buffer. To prevent resource leakage, destroy a buffer in time after use. |
| [int32_t OH_ScsiPeripheral_ParseBasicSenseInfo(uint8_t *senseData, uint8_t senseDataLen, ScsiPeripheral_BasicSenseInfo *senseInfo)](#oh_scsiperipheral_parsebasicsenseinfo) | Parses the basic sense data, including the Information, Command specific information, and Sense key specific fields. |

#### Function Description

#### OH_ScsiPeripheral_Init()

```
int32_t OH_ScsiPeripheral_Init(void)
```

**Description**

Initializes the SCSI Peripheral DDK. This method must be called before calling any other SCSI Peripheral DDK method. After use, OH_ScsiPeripheral_Release must be called to release resources; otherwise, a resource leak will occur.

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to initialize the DDK. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and running normally. |

#### OH_ScsiPeripheral_Release()

```
int32_t OH_ScsiPeripheral_Release(void)
```

**Description**

Releases the SCSI Peripheral DDK. The DDK must first be initialized through OH_ScsiPeripheral_Init and released after the SCSI Peripheral DDK methods are no longer used, to avoid a resource leak.

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_SUCCESS if the interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_NO_PERM if permission verification fails. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_INIT_ERROR if the DDK is uninitialized or DDK initialization fails. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_SERVICE_ERROR if communication with the DDK service fails. Check whether the DDK service is initialized and running normally. |

#### OH_ScsiPeripheral_Open()

```
int32_t OH_ScsiPeripheral_Open(uint64_t deviceId, uint8_t interfaceIndex, ScsiPeripheral_Device **dev)
```

**Description**

Opens the SCSI device specified by deviceId and interfaceIndex. The deviceId can be obtained by shifting the bus number of the USB device left by 32 bits and then performing a bitwise OR operation with its device address. interfaceIndex is the index of the USB interface to be opened. After the device is used, OH_ScsiPeripheral_Close must be called to close the device and release resources; otherwise, a resource leak will occur.

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| uint64_t deviceId | Device ID, which represents the device to operate and can be obtained by querying [OH_Usb_GetDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_getdevices). |
| uint8_t interfaceIndex | Interface index, which is the index of the USB interface corresponding to the SCSI device to open. |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) **dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The DDK is not initialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev is null or *dev is null. Check whether the pointer parameter is correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and running normally. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Memory operation failed. Check the memory status and whether an out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) An I/O error occurred in the DDK. Check whether the device status is normal and the parameters are correct. [SCSIPERIPHERAL_DDK_DEVICE_NOT_FOUND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The device cannot be found by deviceId and interfaceIndex. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_Close()

```
int32_t OH_ScsiPeripheral_Close(ScsiPeripheral_Device **dev)
```

**Description**

Closes the SCSI device, releases the device handle resource, and invalidates it. This method is used in pair with OH_ScsiPeripheral_Open. After the device is used, this method must be called to close the device and release resources; otherwise, a resource leak will occur.

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) **dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The DDK is not initialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev is null or *dev is null. Check whether the pointer parameter is correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and running properly. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) An I/O error occurred in the DDK. Check whether the device status is normal and the parameters are correct. |

#### OH_ScsiPeripheral_TestUnitReady()

```
int32_t OH_ScsiPeripheral_TestUnitReady(ScsiPeripheral_Device *dev, ScsiPeripheral_TestUnitReadyRequest *request, ScsiPeripheral_Response *response)
```

**Description**

Checks whether the logical unit is ready (a logical unit is an independently addressable I/O operation entity in a SCSI device).

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_TestUnitReadyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-testunitreadyrequest) *request | Request of the **test unit ready** command. For details, see [ScsiPeripheral_TestUnitReadyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-testunitreadyrequest). |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Response returned by the **test unit ready** command. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The DDK is uninitialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev, request, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and running normally. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Memory operation failed. Check the memory status and whether an out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) An I/O error occurred in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Transmission timeout. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_Inquiry()

```
int32_t OH_ScsiPeripheral_Inquiry(ScsiPeripheral_Device *dev, ScsiPeripheral_InquiryRequest *request, ScsiPeripheral_InquiryInfo *inquiryInfo, ScsiPeripheral_Response *response)
```

**Description**

Queries basic information about the SCSI device.

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_InquiryRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-inquiryrequest) *request | Request of the **inquiry** command. For details, see [ScsiPeripheral_InquiryRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-inquiryrequest). |
| [ScsiPeripheral_InquiryInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-inquiryinfo) *inquiryInfo | Query result returned by the **inquiry** command. For details, see [ScsiPeripheral_InquiryInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-inquiryinfo). |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Raw response returned by the inquiry command. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_SUCCESS if the interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_NO_PERM if permission verification fails. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_INIT_ERROR if the DDK is uninitialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_INVALID_PARAMETER if dev, request, inquiryInfo, inquiryInfo->data, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_SERVICE_ERROR if communication with the DDK service fails. Check whether the DDK service is initialized and running normally. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_MEMORY_ERROR if a memory operation fails. Check the memory status and whether any out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_IO_ERROR if an I/O error occurs in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_TIMEOUT if a transmission timeout occurs. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_INVALID_OPERATION if the operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_ReadCapacity10()

```
int32_t OH_ScsiPeripheral_ReadCapacity10(ScsiPeripheral_Device *dev, ScsiPeripheral_ReadCapacityRequest *request, ScsiPeripheral_CapacityInfo *capacityInfo, ScsiPeripheral_Response *response)
```

**Description**

Obtains the capacity information about the SCSI device.

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_ReadCapacityRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-readcapacityrequest) *request | Request of the **read capacity** command. For details, see [ScsiPeripheral_ReadCapacityRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-readcapacityrequest). |
| [ScsiPeripheral_CapacityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-capacityinfo) *capacityInfo | Capacity information returned by the **read capacity** command. For details, see [ScsiPeripheral_CapacityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-capacityinfo). |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Original response returned by the **read capacity** command. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The DDK is uninitialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev, request, capacityInfo, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and running normally. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Memory operation failed. Check the memory status and whether any out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) An I/O error occurred in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Transmission timeout. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_RequestSense()

```
int32_t OH_ScsiPeripheral_RequestSense(ScsiPeripheral_Device *dev, ScsiPeripheral_RequestSenseRequest *request, ScsiPeripheral_Response *response)
```

**Description**

Obtains the Sense Data (information returned by the SCSI device to the host, used to report the device status, error information, and diagnostic information).

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_RequestSenseRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-requestsenserequest) *request | Request of the **Request Sense** command. For details, see [ScsiPeripheral_RequestSenseRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-requestsenserequest). |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Response returned by the **Request Sense** command. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if the interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if permission verification fails. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if the DDK is uninitialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if dev, request, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if communication with the DDK service fails. Check whether the DDK service is initialized and in normal operation. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if a memory operation fails. Check the memory status and whether an out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if an I/O error occurs in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if a transmission timeout occurs. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns this code if the operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_Read10()

```
int32_t OH_ScsiPeripheral_Read10(ScsiPeripheral_Device *dev, ScsiPeripheral_IORequest *request, ScsiPeripheral_Response *response)
```

**Description**

Reads data from the specified logical block(s).

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_IORequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-iorequest) *request | Request of the **read** command. For details, see [ScsiPeripheral_IORequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-iorequest). |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Response returned by the **read** command. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_SUCCESS if the interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_NO_PERM if permission verification fails. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_INIT_ERROR if the DDK is uninitialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_INVALID_PARAMETER if dev, request, request->data, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_SERVICE_ERROR if communication with the DDK service fails. Check whether the DDK service is initialized and running normally. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_MEMORY_ERROR if a memory operation fails. Check the memory status and whether an out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_IO_ERROR if an I/O error occurs in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_TIMEOUT if a transmission timeout occurs. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Returns SCSIPERIPHERAL_DDK_INVALID_OPERATION if the operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_Write10()

```
int32_t OH_ScsiPeripheral_Write10(ScsiPeripheral_Device *dev, ScsiPeripheral_IORequest *request, ScsiPeripheral_Response *response)
```

**Description**

Writes data to the specified logical block(s) of a device.

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_IORequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-iorequest) *request | Request of the **write** command. For details, see [ScsiPeripheral_IORequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-iorequest). |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Response returned by the **write** command. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The DDK is not initialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev, request, request->data, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and running normally. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Memory operation failed. Check the memory status and whether any out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) An I/O error occurred in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Transmission timeout. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_Verify10()

```
int32_t OH_ScsiPeripheral_Verify10(ScsiPeripheral_Device *dev, ScsiPeripheral_VerifyRequest *request, ScsiPeripheral_Response *response)
```

**Description**

Verifies the specified logical block(s).

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_VerifyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-verifyrequest) *request | Request of the **verify** command. For details, see [ScsiPeripheral_VerifyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-verifyrequest). |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Response returned by the **verify** command. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The DDK is uninitialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev is null, request is null, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and in normal operation. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Memory operation failed. Check the memory status and whether an out-of-bounds operation exists. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) An I/O error occurred in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Transmission timeout. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_SendRequestByCdb()

```
int32_t OH_ScsiPeripheral_SendRequestByCdb(ScsiPeripheral_Device *dev, ScsiPeripheral_Request *request, ScsiPeripheral_Response *response)
```

**Description**

Sends a SCSI command in the form of a CDB (Command Descriptor Block).

**Required permissions**: ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| [ScsiPeripheral_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-request) *request | Pointer to the CDB request. For details, see [ScsiPeripheral_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-request). When calling this API, ensure that the data field is not empty and the cdbLength field is not 0. |
| [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response) *response | Pointer to the CDB response. For details, see [ScsiPeripheral_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-response). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_NO_PERM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Permission verification failed. Ensure that the application has obtained the ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL permission. [SCSIPERIPHERAL_DDK_INIT_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The DDK is uninitialized. Call OH_ScsiPeripheral_Init to initialize it first. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev is null, request is null, request->data is null, request->cdbLength is 0, or response is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Failed to communicate with the DDK service. Check whether the DDK service is initialized and running normally. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Memory operation failed. Check the memory status and whether there is an out-of-bounds operation. [SCSIPERIPHERAL_DDK_IO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) An I/O error occurred in the DDK. Check whether the device status is normal and whether the parameters are correct. [SCSIPERIPHERAL_DDK_TIMEOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) Transmission timeout. Check the device status or increase the timeout duration appropriately. [SCSIPERIPHERAL_DDK_INVALID_OPERATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The operation is not supported. Check the device specification and status. |

#### OH_ScsiPeripheral_CreateDeviceMemMap()

```
int32_t OH_ScsiPeripheral_CreateDeviceMemMap(ScsiPeripheral_Device *dev, size_t size, ScsiPeripheral_DeviceMemMap **devMmap)
```

**Description**

Creates a buffer. After the buffer is used, call [OH_ScsiPeripheral_DestroyDeviceMemMap()](#oh_scsiperipheral_destroydevicememmap) to destroy the buffer; otherwise, a resource leak will occur.

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device) *dev | Device handle. For details, see [ScsiPeripheral_Device](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-device). |
| size_t size | Size of the buffer, in bytes. |
| [ScsiPeripheral_DeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-devicememmap) **devMmap | The created buffer is returned to the caller through this parameter. For details, see [ScsiPeripheral_DeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-devicememmap). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) The interface is called successfully. [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) dev is null, devMmap is null, or *devMmap is null. Check whether the pointer parameters are correct. [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) A memory operation fails. Check the memory status and whether an out-of-bounds operation exists. |

#### OH_ScsiPeripheral_DestroyDeviceMemMap()

```
int32_t OH_ScsiPeripheral_DestroyDeviceMemMap(ScsiPeripheral_DeviceMemMap *devMmap)
```

**Description**

Destroys a buffer. To prevent resource leakage, destroy a buffer in time after use.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ScsiPeripheral_DeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-devicememmap) *devMmap | Pointer to the buffer to be destroyed, which is created by [OH_ScsiPeripheral_CreateDeviceMemMap()](#oh_scsiperipheral_createdevicememmap). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) if the interface is called successfully. Returns [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) if devMmap is null. Check whether the pointer parameter is correct. Returns [SCSIPERIPHERAL_DDK_MEMORY_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) if a memory operation fails. Check the memory status and whether an out-of-bounds operation exists. |

#### OH_ScsiPeripheral_ParseBasicSenseInfo()

```
int32_t OH_ScsiPeripheral_ParseBasicSenseInfo(uint8_t *senseData, uint8_t senseDataLen, ScsiPeripheral_BasicSenseInfo *senseInfo)
```

**Description**

Parses the basic Sense Data, including the Information, Command specific information, and Sense key specific fields.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| uint8_t *senseData | Pointer to the Sense Data to be parsed. |
| uint8_t senseDataLen | Length of the Sense Data, that is, the length of the data pointed to by the senseData parameter, in bytes. |
| [ScsiPeripheral_BasicSenseInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-basicsenseinfo) *senseInfo | Basic sense data after parsing. For details, see [ScsiPeripheral_BasicSenseInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-basicsenseinfo). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns [SCSIPERIPHERAL_DDK_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) if the interface is called successfully. Returns [SCSIPERIPHERAL_DDK_INVALID_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#scsiperipheral_ddkerrcode) if the senseData format is neither descriptor nor fixed format, or senseDataLen is less than [SCSIPERIPHERAL_MIN_DESCRIPTOR_FORMAT_SENSE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#macros) or senseDataLen is less than [SCSIPERIPHERAL_MIN_FIXED_FORMAT_SENSE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#macros). |
