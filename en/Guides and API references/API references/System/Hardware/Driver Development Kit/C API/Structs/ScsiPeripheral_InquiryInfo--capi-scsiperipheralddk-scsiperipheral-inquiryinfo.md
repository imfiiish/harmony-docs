---
title: "ScsiPeripheral_InquiryInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-inquiryinfo
fileName: capi-scsiperipheralddk-scsiperipheral-inquiryinfo
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# ScsiPeripheral_InquiryInfo

```
typedef struct ScsiPeripheral_InquiryInfo {...} ScsiPeripheral_InquiryInfo
```

#### Overview

SCSI INQUIRY data, used to store the query result of the INQUIRY command of a SCSI peripheral.

**Since**: 18

**Related module**: [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk)

**Header file**: [scsi_peripheral_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t deviceType | Device type of the SCSI peripheral. For details about the specific type values, see the SCSI standard protocol. |
| char idVendor[[SCSIPERIPHERAL_VENDOR_ID_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#macros) + 1] | Vendor ID. |
| char idProduct[[SCSIPERIPHERAL_PRODUCT_ID_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#macros) + 1] | Product ID. |
| char revProduct[[SCSIPERIPHERAL_PRODUCT_REV_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsi-peripheral-types-h#macros) + 1] | Product version. |
| [ScsiPeripheral_DeviceMemMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-devicememmap)* data | Pointer to the device memory map, used to store the queried data. |
