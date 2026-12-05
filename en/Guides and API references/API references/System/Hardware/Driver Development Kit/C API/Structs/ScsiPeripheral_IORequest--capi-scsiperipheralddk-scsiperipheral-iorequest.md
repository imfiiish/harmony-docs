---
title: "ScsiPeripheral_IORequest"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-iorequest
fileName: capi-scsiperipheralddk-scsiperipheral-iorequest
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# ScsiPeripheral_IORequest

```
typedef struct ScsiPeripheral_IORequest {...} ScsiPeripheral_IORequest
```

#### Overview

Request parameters for read/write operations. This struct defines the request parameters required for read/write operations on a SCSI peripheral, including the logical block start address, transfer length, and control information.

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t lbAddress | Start logical block address, which specifies the start logical block position of the SCSI peripheral read/write operation. |
| uint16_t transferLength | Number of consecutive logical blocks to operate on. The value must be a positive integer and must not exceed the maximum number of logical blocks that the device can transfer in a single operation. |
| uint8_t control | Control field, which specifies the control flags of the SCSI command, such as priority and linked command options. |
| uint8_t byte1 | First byte of the SCSI Command Descriptor Block (CDB), which usually contains the operation code and operation group information. |
| uint8_t byte6 | Sixth byte of the SCSI Command Descriptor Block (CDB), which contains different parameters or flag information depending on the command type. |
| [ScsiPeripheral_DeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-devicememmap)* data | Buffer for data transmission. |
| uint32_t timeout | Timeout interval, in milliseconds. |
