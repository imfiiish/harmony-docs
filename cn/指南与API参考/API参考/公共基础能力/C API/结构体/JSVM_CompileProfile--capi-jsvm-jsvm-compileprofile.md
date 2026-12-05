---
title: "JSVM_CompileProfile"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-jsvm-compileprofile
fileName: capi-jsvm-jsvm-compileprofile
lang: cn
section: "指南与API参考 > API参考 > 公共基础能力 > C API > 结构体"
updated: "2026-11-30 07:15:23"
---
# JSVM_CompileProfile

```
typedef const struct {...} JSVM_CompileProfile
```

#### 概述

与JSVM_COMPILE_COMPILE_PROFILE一起传递的编译采样文件。

**使用场景：** 用于应用二次启动时的预编译优化，可提升应用启动速度和运行性能。适用于需要优化启动性能的应用场景。

**系统能力：** SystemCapability.ArkCompiler.JSVM

**起始版本：** 12

**相关模块：** [JSVM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm)

**所在头文件：** [jsvm_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-jsvm-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int *profile | 编译采样文件的指针。 |
| size_t length | 编译采样文件的大小。 |
