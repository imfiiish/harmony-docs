---
title: "Rcp_DebugInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___debug_info
fileName: _rcp___debug_info
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:33"
---
# Rcp_DebugInfo

#### 概述

描述存储在[Rcp_Response](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___response)中的调试信息的结构。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_DebugEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_debugevent) [type](#type) | 调试事件类型。 |
| [Rcp_Buffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___buffer) [data](#data) | 调试信息。 |
| struct [Rcp_DebugInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___debug_info) * [next](#next) | 链式存储。指向下一个[Rcp_DebugInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___debug_info)。 |

#### 结构体成员变量说明

#### data

```
Rcp_Buffer Rcp_DebugInfo::data
```

**描述**

调试信息。

#### next

```
struct Rcp_DebugInfo* Rcp_DebugInfo::next
```

**描述**

链式存储。指向下一个[Rcp_DebugInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___debug_info)。

#### type

```
Rcp_DebugEvent Rcp_DebugInfo::type
```

**描述**

调试事件类型。
