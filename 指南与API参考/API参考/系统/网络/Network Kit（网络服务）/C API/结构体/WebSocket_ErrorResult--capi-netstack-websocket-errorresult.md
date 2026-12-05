---
title: "WebSocket_ErrorResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-websocket-errorresult
fileName: capi-netstack-websocket-errorresult
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# WebSocket_ErrorResult

```
struct WebSocket_ErrorResult {...}
```

#### 概述

WebSocket客户端来自服务端连接错误的参数。

**起始版本：** 11

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_websocket_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t errorCode | 错误码。 |
| const char *errorMessage | 错误的消息。 |
