---
title: "WindowManager_WindowSnapshotConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-windowmanager-windowmanager-windowsnapshotconfig
fileName: capi-windowmanager-windowmanager-windowsnapshotconfig
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# WindowManager_WindowSnapshotConfig

```
typedef struct {...} WindowManager_WindowSnapshotConfig
```

#### 概述

主窗口截图的配置项。

**起始版本：** 21

**相关模块：** [WindowManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-windowmanager)

**所在头文件：** [oh_window_comm.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-window-comm-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool useCache | 是否使用主窗口的已有截图。默认值为true。 true表示使用主窗口的已有截图，若主窗口无保存的截图，则使用主窗口的最新截图。false表示使用主窗口的最新截图。 |
