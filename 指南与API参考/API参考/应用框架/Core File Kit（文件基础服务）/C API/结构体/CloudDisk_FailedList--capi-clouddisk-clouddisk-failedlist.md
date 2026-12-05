---
title: "CloudDisk_FailedList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-clouddisk-failedlist
fileName: capi-clouddisk-clouddisk-failedlist
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 结构体"
updated: "2026-11-30 07:20:40"
---
# CloudDisk_FailedList

```
typedef struct CloudDisk_FailedList {...} CloudDisk_FailedList
```

#### 概述

同步操作中失败的文件列表信息。该结构包含文件路径信息以及失败的具体错误原因。

**起始版本：** 21

**相关模块：** [CloudDisk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk)

**所在头文件：** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [CloudDisk_PathInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) pathInfo | 失败文件的绝对路径信息。 |
| [CloudDisk_ErrorReason](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#clouddisk_errorreason) errorReason | 文件同步失败的原因。 |
