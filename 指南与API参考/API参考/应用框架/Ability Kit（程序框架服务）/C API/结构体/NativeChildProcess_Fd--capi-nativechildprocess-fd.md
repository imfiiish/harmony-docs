---
title: "NativeChildProcess_Fd"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativechildprocess-fd
fileName: capi-nativechildprocess-fd
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:19:41"
---
# NativeChildProcess_Fd

```
typedef struct {...} NativeChildProcess_Fd
```

#### 概述

传递给子进程的文件描述符信息。

**起始版本：** 13

**相关模块：** [ChildProcess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-childprocess)

**所在头文件：** [native_child_process.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-child-process-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* fdName | 文件描述符的键，最大长度为20字符。 |
| int32_t fd | 文件描述符的值。 |
| struct [NativeChildProcess_Fd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativechildprocess-fd)* next | 指向下一个文件描述符结构体的指针。 |
