---
title: "ScsiPeripheral_InquiryInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-inquiryinfo
fileName: capi-scsiperipheralddk-scsiperipheral-inquiryinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# ScsiPeripheral_InquiryInfo

```
typedef struct ScsiPeripheral_InquiryInfo {...} ScsiPeripheral_InquiryInfo
```

#### 概述

SCSI INQUIRY 数据，用于存储SCSI外设的INQUIRY命令查询结果。

**起始版本：** 18

**相关模块：** [ScsiPeripheralDDK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk)

**所在头文件：** [scsi_peripheral_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t deviceType | SCSI外设的设备类型，具体类型值定义参见SCSI标准协议。 |
| char idVendor[[SCSIPERIPHERAL_VENDOR_ID_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h#宏定义) + 1] | 制造商 ID。 |
| char idProduct[[SCSIPERIPHERAL_PRODUCT_ID_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h#宏定义) + 1] | 产品 ID。 |
| char revProduct[[SCSIPERIPHERAL_PRODUCT_REV_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h#宏定义) + 1] | 产品版本。 |
| [ScsiPeripheral_DeviceMemMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-devicememmap)* data | 指向设备内存映射的指针，用于存储查询得到的数据。 |
