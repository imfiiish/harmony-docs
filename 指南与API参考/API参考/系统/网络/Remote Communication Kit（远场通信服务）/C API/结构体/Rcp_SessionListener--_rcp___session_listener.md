---
title: "Rcp_SessionListener"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___session_listener
fileName: _rcp___session_listener
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_SessionListener

#### 概述

关闭或取消会话事件的回调函数。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| void(* [onClosed](#onclosed) )(void) | 此函数在[Rcp_Session](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_session)关闭时调用此函数。 |
| void(* [onCanceled](#oncanceled) )(void) | 此函数在[Rcp_Session](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_session)取消时调用此函数。 |

#### 结构体成员变量说明

#### onCanceled

```
void(* Rcp_SessionListener::onCanceled) (void)
```

**描述**

此函数在[Rcp_Session](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_session)取消时调用此函数。

#### onClosed

```
void(* Rcp_SessionListener::onClosed) (void)
```

**描述**

此函数在[Rcp_Session](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_session)关闭时调用此函数。
