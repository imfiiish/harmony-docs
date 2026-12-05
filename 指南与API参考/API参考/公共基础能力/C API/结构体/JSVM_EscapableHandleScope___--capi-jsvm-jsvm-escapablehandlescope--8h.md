---
title: "JSVM_EscapableHandleScope__*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-jsvm-escapablehandlescope--8h
fileName: capi-jsvm-jsvm-escapablehandlescope--8h
lang: cn
section: "指南与API参考 > API参考 > 公共基础能力 > C API > 结构体"
updated: "2026-11-30 07:15:23"
---
# JSVM_EscapableHandleScope__*

```
typedef struct JSVM_EscapableHandleScope__* JSVM_EscapableHandleScope
```

#### 概述

表示一种特殊类型的handle scope，用于将在特定handle scope内创建的值返回到父作用域。

**使用场景：** 当需要在子函数中创建JS对象并将其返回给父函数或更上层作用域时使用，在JSVM API开发中，需要将局部创建的JS值传递出当前作用域的场景。

**系统能力：** SystemCapability.ArkCompiler.JSVM

**起始版本：** 11

**相关模块：** [JSVM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm)

**所在头文件：** [jsvm_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-types-h)
