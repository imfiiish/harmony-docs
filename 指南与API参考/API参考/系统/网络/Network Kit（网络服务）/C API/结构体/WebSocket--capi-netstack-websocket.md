---
title: "WebSocket"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-websocket
fileName: capi-netstack-websocket
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# WebSocket

```
struct WebSocket {...}
```

#### 概述

WebSocket客户端结构体。

**起始版本：** 11

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_websocket_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [WebSocket_OnOpenCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onopencallback) onOpen | 客户端接收连接消息的回调指针。 |
| [WebSocket_OnMessageCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onmessagecallback) onMessage | 客户端接收消息的回调指针。 |
| [WebSocket_OnErrorCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onerrorcallback) onError | 客户端接收错误消息的回调指针。 |
| [WebSocket_OnCloseCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onclosecallback) onClose | 客户端接收关闭消息的回调指针。 |
| [WebSocket_RequestOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-websocket-requestoptions) requestOptions | 客户端建立连接请求内容。 |
