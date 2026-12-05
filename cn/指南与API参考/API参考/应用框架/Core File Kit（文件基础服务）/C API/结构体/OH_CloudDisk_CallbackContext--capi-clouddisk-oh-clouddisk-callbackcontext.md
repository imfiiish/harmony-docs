---
title: "OH_CloudDisk_CallbackContext"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-callbackcontext
fileName: capi-clouddisk-oh-clouddisk-callbackcontext
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 结构体"
updated: "2026-11-30 07:22:02"
---
# OH_CloudDisk_CallbackContext

```
typedef union OH_CloudDisk_CallbackContext {...} OH_CloudDisk_CallbackContext
```

#### 概述

回调请求上下文信息联合体。

**起始版本：** 26.0.1

**相关模块：** [CloudDisk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk)

**所在头文件：** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_CloudDisk_FetchDataRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-fetchdatarequest) *fetchData | 获取数据请求。当callbackType为OH_CLOUD_DISK_CALLBACK_TYPE_FETCH_DATA时生效。 **起始版本：** 26.0.1 |
| [CloudDisk_PathInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) *cancelFetchData | 取消获取数据请求。当callbackType为OH_CLOUD_DISK_CALLBACK_TYPE_CANCEL_FETCH_DATA时生效。 **起始版本：** 26.0.1 |
| [OH_CloudDisk_DehydrateInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-dehydrateinfo) *dehydrateData | 脱水授权请求。当callbackType为OH_CLOUD_DISK_CALLBACK_TYPE_DEHYDRATE时生效。 **起始版本：** 26.0.1 |
