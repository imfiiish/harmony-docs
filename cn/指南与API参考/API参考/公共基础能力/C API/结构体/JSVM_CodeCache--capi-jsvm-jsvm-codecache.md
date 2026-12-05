---
title: "JSVM_CodeCache"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-jsvm-codecache
fileName: capi-jsvm-jsvm-codecache
lang: cn
section: "指南与API参考 > API参考 > 公共基础能力 > C API > 结构体"
updated: "2026-11-30 07:15:23"
---
# JSVM_CodeCache

```
typedef struct {...} JSVM_CodeCache
```

#### 概述

表示当id为JSVM_COMPILE_CODE_CACHE时，content的类型。

**系统能力：** SystemCapability.ArkCompiler.JSVM

**起始版本：** 12

**相关模块：** [JSVM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm)

**所在头文件：** [jsvm_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t* cache | 缓存地址。 |
| size_t length | 缓存大小。 |
