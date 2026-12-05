---
title: "ScsiPeripheral_BasicSenseInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-basicsenseinfo
fileName: capi-scsiperipheralddk-scsiperipheral-basicsenseinfo
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# ScsiPeripheral_BasicSenseInfo

```
typedef struct ScsiPeripheral_BasicSenseInfo {...} ScsiPeripheral_BasicSenseInfo
```

#### Overview

Defines the basic information struct of SCSI Sense Data, which is used to encapsulate the sense data returned after a SCSI command is executed. This struct contains the response code, status flags, and various information fields, and is used by the driver to obtain and analyze the error status and command execution result of a SCSI device.

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t responseCode | Response code. It is automatically set by the driver layer when Sense Data is received. |
| bool valid | Valid flag. When it is true, the information and commandSpecific fields are valid; when it is false, these fields should be ignored. Check this flag before use to avoid reading invalid data. |
| uint64_t information | Information field. Its value follows the SCSI standard protocol. |
| uint64_t commandSpecific | Command-specific information field. Its value follows the SCSI standard protocol. |
| bool sksv | Flag of the sense key specific field. When it is true, the senseKeySpecific field is valid and contains sense key specific data; when it is false, the senseKeySpecific field should be ignored. Check this flag before use to avoid reading invalid data. |
| uint32_t senseKeySpecific | Sense key specific field. Its value follows the SCSI standard protocol. |
