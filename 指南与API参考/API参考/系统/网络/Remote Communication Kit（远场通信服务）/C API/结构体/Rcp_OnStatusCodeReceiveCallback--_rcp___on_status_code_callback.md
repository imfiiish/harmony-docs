---
title: "Rcp_OnStatusCodeReceiveCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_status_code_callback
fileName: _rcp___on_status_code_callback
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_OnStatusCodeReceiveCallback

#### 概述

响应的状态码接收回调函数。可以通过[HMS_Rcp_SetRequestOnStatusCodeReceiveCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#hms_rcp_setrequestonstatuscodereceivecallback)为请求设置相应回调函数。

**起始版本：** 6.0.1(21)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_OnStatusCodeReceiveCallbackFunc](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_onstatuscodereceivecallbackfunc) [callback](#callback) | 请求过程中接收响应状态码的回调函数。 |
| void *[usrObject](#usrobject) | 用户定义的对象，在回调函数中使用。 |

#### 结构体成员变量说明

#### callback

```
Rcp_OnStatusCodeReceiveCallbackFunc Rcp_OnStatusCodeReceiveCallback::callback
```

**描述**

响应状态码接收回调函数。

#### usrObject

```
void* Rcp_OnStatusCodeReceiveCallback::usrObject
```

**描述**

用户定义的对象，在回调函数中使用。
