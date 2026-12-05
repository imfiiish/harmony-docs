---
title: "RawFile64"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rawfile-rawfile64
fileName: capi-rawfile-rawfile64
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:20:15"
---
# RawFile64

```
typedef struct RawFile64 RawFile64
```

#### 概述

RawFile64表示一个已打开的rawfile对象，用于访问2GB及以上的大文件。通过[OH_ResourceManager_OpenRawFile64](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawfile64)函数获取，使用完后须调用[OH_ResourceManager_CloseRawFile64](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile64)关闭并释放。

**起始版本：** 11

**相关模块：** [rawfile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rawfile)

**所在头文件：** [raw_file.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-file-h)
