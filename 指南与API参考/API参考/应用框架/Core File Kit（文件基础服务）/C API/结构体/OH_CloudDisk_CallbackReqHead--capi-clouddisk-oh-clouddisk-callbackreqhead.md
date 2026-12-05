---
title: "OH_CloudDisk_CallbackReqHead"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-callbackreqhead
fileName: capi-clouddisk-oh-clouddisk-callbackreqhead
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 结构体"
updated: "2026-11-30 07:21:54"
---
# OH_CloudDisk_CallbackReqHead

```
typedef struct OH_CloudDisk_CallbackReqHead {...} OH_CloudDisk_CallbackReqHead
```

#### 概述

云盘回调请求头信息。

**起始版本：** 26.0.1

**相关模块：** [CloudDisk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk)

**所在头文件：** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [CloudDisk_SyncFolderPath](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) syncFolderPath | 回调请求所属同步根路径。 **起始版本：** 26.0.1 |
| [OH_CloudDisk_CallbackType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#oh_clouddisk_callbacktype) callbackType | 回调请求类型。 **起始版本：** 26.0.1 |
| [OH_CloudDisk_DataBuf](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-databuf) reqKey | 水合请求标识。 **起始版本：** 26.0.1 |
