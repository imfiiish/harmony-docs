---
title: "OH_CloudDisk_DataBuf"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-databuf
fileName: capi-clouddisk-oh-clouddisk-databuf
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 结构体"
updated: "2026-11-30 07:21:51"
---
# OH_CloudDisk_DataBuf

```
typedef struct OH_CloudDisk_DataBuf {...} OH_CloudDisk_DataBuf
```

#### 概述

云盘数据缓冲区信息。

**起始版本：** 26.0.1

**相关模块：** [CloudDisk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk)

**所在头文件：** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t *data | 数据缓冲区指针。 **起始版本：** 26.0.1 |
| uint64_t dataSize | 数据缓冲区大小，以字节为单位。 **起始版本：** 26.0.1 |
