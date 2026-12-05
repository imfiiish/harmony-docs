---
title: "ArkUI_NumberValue"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-numbervalue
fileName: capi-arkui-nativemodule-arkui-numbervalue
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# ArkUI_NumberValue

```
typedef union {...} ArkUI_NumberValue
```

#### 概述

ArkUI在Native侧使用的数字类型，用于通过统一类型承载浮点、有符号整型和无符号整型数值。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [common_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-common-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float f32 | 浮点类型的变量，用于存储浮点类型的数值。 |
| int32_t i32 | 有符号整型的变量，用于存储有符号整型的数值。 |
| uint32_t u32 | 无符号整型的变量，用于存储无符号整型的数值。 |
