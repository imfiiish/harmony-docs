---
title: "ScsiPeripheral_TestUnitReadyRequest"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-testunitreadyrequest
fileName: capi-scsiperipheralddk-scsiperipheral-testunitreadyrequest
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# ScsiPeripheral_TestUnitReadyRequest

```
typedef struct ScsiPeripheral_TestUnitReadyRequest {...} ScsiPeripheral_TestUnitReadyRequest
```

#### Overview

Request struct for the SCSI command (TEST UNIT READY), which is typically used to check whether a logical unit is ready (a logical unit is an independently addressable I/O operation entity in a SCSI device).

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t control | Control field, used to specify the control information of the SCSI command. |
| uint32_t timeout | Timeout interval, in milliseconds. |
