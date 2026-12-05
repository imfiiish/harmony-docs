---
title: "NativeChildProcess_FdList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativechildprocess-fdlist
fileName: capi-nativechildprocess-fdlist
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:19:57"
---
# NativeChildProcess_FdList

```
typedef struct NativeChildProcess_FdList {...} NativeChildProcess_FdList
```

#### 概述

传递给子进程的文件描述符信息列表，文件描述符记录个数不能超过16个，超过限制将导致创建子进程失败。

**起始版本：** 13

**相关模块：** [ChildProcess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-childprocess)

**所在头文件：** [native_child_process.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-child-process-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| struct [NativeChildProcess_Fd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativechildprocess-fd)* head | 子进程文件描述符记录链表中的第一个记录。 |
