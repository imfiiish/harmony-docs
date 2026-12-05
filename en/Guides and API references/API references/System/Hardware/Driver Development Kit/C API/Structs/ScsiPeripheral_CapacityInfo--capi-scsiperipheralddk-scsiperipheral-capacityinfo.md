---
title: "ScsiPeripheral_CapacityInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-capacityinfo
fileName: capi-scsiperipheralddk-scsiperipheral-capacityinfo
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# ScsiPeripheral_CapacityInfo

```
typedef struct ScsiPeripheral_CapacityInfo {...} ScsiPeripheral_CapacityInfo
```

#### Overview

SCSI READ CAPACITY struct. It is used to obtain the storage capacity information of a device when developing SCSI device drivers, and supports operations such as partition management, available space check, and storage resource allocation.

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t lbAddress | Returned logical block address, which indicates the number of the last addressable logical block. The total number of logical blocks is this value plus 1. |
| uint32_t lbLength | Length of a single logical block (unit: Byte). Indicates the byte size of each logical block, which is usually a standard value such as 512, 2048, or 4096, depending on the device type and formatting method. |
