---
title: "WhitePointArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativecolorspacemanager-whitepointarray
fileName: capi-nativecolorspacemanager-whitepointarray
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# WhitePointArray

```
typedef struct {...} WhitePointArray
```

#### 概述

提供白点数组结构体，白点是在当前色域中表示白色的坐标。

**起始版本：** 13

**相关模块：** [NativeColorSpaceManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativecolorspacemanager)

**所在头文件：** [native_color_space_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-color-space-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float arr[2] | 表示白点坐标数组。arr[0]表示x坐标，arr[1]表示y坐标，用于在色域空间中精确定义白色基准点，影响色域的显示效果和颜色准确性。 |
