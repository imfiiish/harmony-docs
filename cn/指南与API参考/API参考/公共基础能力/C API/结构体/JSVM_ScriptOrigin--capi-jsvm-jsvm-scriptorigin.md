---
title: "JSVM_ScriptOrigin"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-jsvm-scriptorigin
fileName: capi-jsvm-jsvm-scriptorigin
lang: cn
section: "指南与API参考 > API参考 > 公共基础能力 > C API > 结构体"
updated: "2026-11-30 07:15:23"
---
# JSVM_ScriptOrigin

```
typedef struct {...} JSVM_ScriptOrigin
```

#### 概述

某段JavaScript代码的原始信息，如sourceMap路径、源文件名、源文件中的起始行/列号等。

**系统能力：** SystemCapability.ArkCompiler.JSVM

**起始版本：** 12

**相关模块：** [JSVM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm)

**所在头文件：** [jsvm_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char* sourceMapUrl | Sourcemap 路径。 |
| const char* resourceName | 源文件名。 |
| size_t resourceLineOffset | 这段代码在源文件中的起始行号。 |
| size_t resourceColumnOffset | 这段代码在源文件中的起始列号。 |
