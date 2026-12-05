---
title: "Rcp_OnProgressCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_progress_callback
fileName: _rcp___on_progress_callback
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_OnProgressCallback

#### 概述

收发时回调配置，在[Rcp_EventsHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___events_handler)中配置。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_OnProgressCallbackFunc](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_onprogresscallbackfunc) [callback](#callback) | 收发过程中的回调函数。 |
| void * [usrObject](#usrobject) | 用户定义的对象，在回调函数中使用。 |

#### 结构体成员变量说明

#### callback

```
Rcp_OnProgressCallbackFunc Rcp_OnProgressCallback::callback
```

**描述**

收发过程中的回调函数。

#### usrObject

```
void* Rcp_OnProgressCallback::usrObject
```

**描述**

用户定义的对象，在回调函数中使用。
