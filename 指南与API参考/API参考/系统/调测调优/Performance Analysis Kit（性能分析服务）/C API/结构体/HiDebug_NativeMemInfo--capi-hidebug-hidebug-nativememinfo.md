---
title: "HiDebug_NativeMemInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-hidebug-nativememinfo
fileName: capi-hidebug-hidebug-nativememinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 调测调优 > Performance Analysis Kit（性能分析服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# HiDebug_NativeMemInfo

```
typedef struct HiDebug_NativeMemInfo {...} HiDebug_NativeMemInfo
```

#### 概述

应用程序进程本机内存信息结构类型定义。

**起始版本：** 12

**相关模块：** [HiDebug](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug)

**所在头文件：** [hidebug_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t pss | 进程比例集内存大小，以KB为单位。 |
| uint32_t vss | 虚拟内存大小，以KB为单位。 |
| uint32_t rss | 常驻集大小，以KB为单位。 |
| uint32_t sharedDirty | 共享脏内存的大小，以KB为单位。 |
| uint32_t privateDirty | 专用脏内存的大小，以KB为单位。 |
| uint32_t sharedClean | 共享干净内存的大小，以KB为单位。 |
| uint32_t privateClean | 专用干净内存的大小，以KB为单位。 |
