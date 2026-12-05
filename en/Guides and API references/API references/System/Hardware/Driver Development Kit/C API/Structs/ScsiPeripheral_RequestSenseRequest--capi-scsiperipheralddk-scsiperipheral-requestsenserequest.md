---
title: "ScsiPeripheral_RequestSenseRequest"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-requestsenserequest
fileName: capi-scsiperipheralddk-scsiperipheral-requestsenserequest
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# ScsiPeripheral_RequestSenseRequest

```
typedef struct ScsiPeripheral_RequestSenseRequest {...} ScsiPeripheral_RequestSenseRequest
```

#### Overview

Request structure of the SCSI command (REQUEST SENSE), which is typically used to obtain device error information.

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t allocationLength | Allocation length field, which specifies the size of the buffer prepared by the request initiator (usually the host) for the response data, in bytes. |
| uint8_t control | Control field, which specifies the control information of the SCSI command. |
| uint8_t byte1 | First byte of the CDB (Command Descriptor Block). |
| uint32_t timeout | Timeout interval, in milliseconds. |
