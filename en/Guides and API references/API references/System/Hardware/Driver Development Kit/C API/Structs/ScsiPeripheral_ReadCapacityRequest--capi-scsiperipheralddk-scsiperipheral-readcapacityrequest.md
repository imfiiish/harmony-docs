---
title: "ScsiPeripheral_ReadCapacityRequest"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-readcapacityrequest
fileName: capi-scsiperipheralddk-scsiperipheral-readcapacityrequest
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# ScsiPeripheral_ReadCapacityRequest

```
typedef struct ScsiPeripheral_ReadCapacityRequest {...} ScsiPeripheral_ReadCapacityRequest
```

#### Overview

Defines the request struct for the SCSI READ CAPACITY command, which is used to send a command for reading the storage capacity and helps obtain the logical block size and total number of blocks of the device.

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t lbAddress | Logical block address, which specifies the starting logical block position for reading the capacity. When the value is 0, the overall capacity information of the device is obtained. |
| uint8_t control | Control field, which specifies the control information of the SCSI command. |
| uint8_t byte8 | The eighth byte of the CDB (Command Descriptor Block). |
| uint32_t timeout | Timeout interval, in milliseconds. |
