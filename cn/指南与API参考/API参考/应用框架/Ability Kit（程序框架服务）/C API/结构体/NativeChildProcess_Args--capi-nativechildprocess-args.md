---
title: "NativeChildProcess_Args"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativechildprocess-args
fileName: capi-nativechildprocess-args
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:20:41"
---
# NativeChildProcess_Args

```
typedef struct {...} NativeChildProcess_Args
```

#### 概述

传递给子进程的参数。

**起始版本：** 13

**相关模块：** [ChildProcess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-childprocess)

**所在头文件：** [native_child_process.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-child-process-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* entryParams | 传递给子进程入口函数的参数字符串。entryParams通过IPC传输，IPC传输的数据量最大为200KB（详见[约束与限制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ipc-rpc-overview#约束与限制)），其中部分由系统占用，建议entryParams传入数据量不超过150KB，否则可能导致创建子进程失败。 |
| struct [NativeChildProcess_FdList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativechildprocess-fdlist) fdList | 传递给子进程的文件描述符信息列表，文件描述符记录个数不能超过16个。子进程可通过这些文件描述符与主进程进行通信。 |
