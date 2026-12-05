---
title: "RawFile"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rawfile-rawfile
fileName: capi-rawfile-rawfile
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:19:57"
---
# RawFile

```
typedef struct RawFile RawFile
```

#### 概述

RawFile表示一个已打开的rawfile对象。通过[OH_ResourceManager_OpenRawFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawfile)函数获取，使用完后须调用[OH_ResourceManager_CloseRawFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile)关闭并释放。

**起始版本：** 8

**相关模块：** [rawfile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rawfile)

**所在头文件：** [raw_file.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-file-h)
