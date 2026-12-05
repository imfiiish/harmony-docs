---
title: "ArkUI_IntOffset"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-intoffset
fileName: capi-arkui-nativemodule-arkui-intoffset
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_IntOffset

```
typedef struct {...} ArkUI_IntOffset
```

#### 概述

偏移量，用于描述当前组件相对于父组件的位置。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [common_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t x | 水平方向的偏移量，单位为px。x为正数时组件向右偏移，为负数时向左偏移。 |
| int32_t y | 竖直方向的偏移量，单位为px。y为正数时组件向下偏移，为负数时向上偏移。 |
