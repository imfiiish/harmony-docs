---
title: "WebSocket_CloseResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-websocket-closeresult
fileName: capi-netstack-websocket-closeresult
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# WebSocket_CloseResult

```
struct WebSocket_CloseResult {...}
```

#### 概述

WebSocket客户端接收到服务端关闭的参数。

**起始版本：** 11

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_websocket_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t code | 错误值。 |
| const char *reason | 错误原因。 |
