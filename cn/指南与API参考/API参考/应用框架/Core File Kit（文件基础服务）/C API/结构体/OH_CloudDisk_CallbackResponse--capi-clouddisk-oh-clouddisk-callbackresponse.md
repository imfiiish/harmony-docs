---
title: "OH_CloudDisk_CallbackResponse"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-callbackresponse
fileName: capi-clouddisk-oh-clouddisk-callbackresponse
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 结构体"
updated: "2026-11-30 07:22:07"
---
# OH_CloudDisk_CallbackResponse

```
typedef union OH_CloudDisk_CallbackResponse {...} OH_CloudDisk_CallbackResponse
```

#### 概述

回调响应信息联合体。

**起始版本：** 26.0.1

**相关模块：** [CloudDisk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk)

**所在头文件：** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_CloudDisk_FetchData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-fetchdata) *fetchData | 获取数据响应。当callbackType为OH_CLOUD_DISK_CALLBACK_TYPE_FETCH_DATA时生效。 **起始版本：** 26.0.1 |
