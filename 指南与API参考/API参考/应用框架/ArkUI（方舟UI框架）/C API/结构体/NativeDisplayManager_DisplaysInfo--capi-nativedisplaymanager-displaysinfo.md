---
title: "NativeDisplayManager_DisplaysInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaymanager-displaysinfo
fileName: capi-nativedisplaymanager-displaysinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# NativeDisplayManager_DisplaysInfo

```
typedef struct {...} NativeDisplayManager_DisplaysInfo
```

#### 概述

多显示设备的Display对象。

**起始版本：** 14

**相关模块：** [OH_DisplayManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-displaymanager)

**所在头文件：** [oh_display_info.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-display-info-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t displaysLength | 多显示设备Display对象的数组长度。 |
| [NativeDisplayManager_DisplayInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaymanager-displayinfo)* displaysInfo | 多显示设备Display对象的属性。 |
