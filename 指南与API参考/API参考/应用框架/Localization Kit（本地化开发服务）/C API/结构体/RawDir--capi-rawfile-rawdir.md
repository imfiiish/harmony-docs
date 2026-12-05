---
title: "RawDir"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rawfile-rawdir
fileName: capi-rawfile-rawdir
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:18:51"
---
# RawDir

```
typedef struct RawDir RawDir
```

#### 概述

RawDir表示一个已打开的rawfile目录对象，可用于遍历目录和目录下文件。通过[OH_ResourceManager_OpenRawDir](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawdir)函数获取，使用完后须调用[OH_ResourceManager_CloseRawDir](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_closerawdir)关闭并释放。

**起始版本：** 8

**相关模块：** [rawfile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rawfile)

**所在头文件：** [raw_dir.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-raw-dir-h)
