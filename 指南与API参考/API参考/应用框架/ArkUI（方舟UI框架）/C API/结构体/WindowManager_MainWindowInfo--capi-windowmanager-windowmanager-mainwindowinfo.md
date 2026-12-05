---
title: "WindowManager_MainWindowInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-windowmanager-windowmanager-mainwindowinfo
fileName: capi-windowmanager-windowmanager-mainwindowinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# WindowManager_MainWindowInfo

```
typedef struct {...} WindowManager_MainWindowInfo
```

#### 概述

主窗口信息。

**起始版本：** 21

**相关模块：** [WindowManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-windowmanager)

**所在头文件：** [oh_window_comm.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-window-comm-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint64_t displayId | 主窗口所在的屏幕ID。 |
| int32_t windowId | 主窗口ID。 |
| bool showing | 主窗口的前后台状态。true表示主窗口在前台，false表示主窗口不在前台。 |
| const char* label | 主窗口任务名称。 |
