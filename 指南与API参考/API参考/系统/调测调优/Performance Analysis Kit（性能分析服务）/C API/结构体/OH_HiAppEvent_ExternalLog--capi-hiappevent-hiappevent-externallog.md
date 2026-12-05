---
title: "OH_HiAppEvent_ExternalLog"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hiappevent-hiappevent-externallog
fileName: capi-hiappevent-hiappevent-externallog
lang: cn
section: "指南与API参考 > API参考 > 系统 > 调测调优 > Performance Analysis Kit（性能分析服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# OH_HiAppEvent_ExternalLog

```
typedef struct OH_HiAppEvent_ExternalLog {...} OH_HiAppEvent_ExternalLog
```

#### 概述

OH_HiAppEvent_ExternalLog结构体用于描述external_log故障文件信息，包含文件路径，文件生成时间戳，文件大小和系统事件类型。

**起始版本：** 26.0.1

**相关模块：** [HiAppEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hiappevent)

**所在头文件：** [hiappevent.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hiappevent-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char* filePath | 故障文件路径。 |
| long long generationTs | 故障文件生成时间戳。 |
| long fileSize | 故障文件大小，单位KB。 |
| [OH_HiAppEvent_SysEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hiappevent-h#oh_hiappevent_sysevent) event | 系统事件类型。 |
