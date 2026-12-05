---
title: "ScsiPeripheral_VerifyRequest"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-verifyrequest
fileName: capi-scsiperipheralddk-scsiperipheral-verifyrequest
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# ScsiPeripheral_VerifyRequest

```
typedef struct ScsiPeripheral_VerifyRequest {...} ScsiPeripheral_VerifyRequest
```

#### Overview

Request struct for the SCSI VERIFY command, which is typically used to verify the data integrity of logical blocks.

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t lbAddress | Start address of logical blocks. |
| uint16_t verificationLength | Number of consecutive logical blocks to be verified. |
| uint8_t control | Control field, which specifies the control information of the SCSI command. |
| uint8_t byte1 | First byte of the CDB (Command Descriptor Block). |
| uint8_t byte6 | Sixth byte of the CDB (Command Descriptor Block). |
| uint32_t timeout | Timeout interval, in milliseconds. |
