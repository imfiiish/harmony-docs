---
title: "NativeDisplayManager_CutoutInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaymanager-cutoutinfo
fileName: capi-nativedisplaymanager-cutoutinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# NativeDisplayManager_CutoutInfo

```
typedef struct {...} NativeDisplayManager_CutoutInfo
```

#### 概述

挖孔屏、刘海屏、瀑布屏等不可用屏幕区域信息。

**起始版本：** 12

**相关模块：** [OH_DisplayManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-displaymanager)

**所在头文件：** [oh_display_info.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-display-info-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t boundingRectsLength | 挖孔屏、刘海屏等不可用屏幕区域的数量。 |
| [NativeDisplayManager_Rect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaymanager-rect)* boundingRects | 挖孔屏、刘海屏等不可用屏幕区域的边界矩形。 |
| [NativeDisplayManager_WaterfallDisplayAreaRects](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaymanager-waterfalldisplayarearects) waterfallDisplayAreaRects | 瀑布屏曲面部分显示区域。 |
