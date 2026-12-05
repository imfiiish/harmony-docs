---
title: "WebSocket_OpenResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-websocket-openresult
fileName: capi-netstack-websocket-openresult
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# WebSocket_OpenResult

```
struct WebSocket_OpenResult {...}
```

#### 概述

WebSocket客户端来自服务端连接成功的参数。

**起始版本：** 11

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_websocket_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t code | WebSocket客户端连接成功码。 |
| const char *reason | WebSocket客户端连接成功原因。 |
