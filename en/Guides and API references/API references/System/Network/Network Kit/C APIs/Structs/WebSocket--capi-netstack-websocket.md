---
title: "WebSocket"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket
fileName: capi-netstack-websocket
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# WebSocket

```
struct WebSocket {...}
```

#### Overview

Defines the WebSocket client struct.

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_websocket_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [WebSocket_OnOpenCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onopencallback) onOpen | Pointer to the callback invoked when the WebSocket client receives a connection message. |
| [WebSocket_OnMessageCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onmessagecallback) onMessage | Pointer to the callback invoked when the WebSocket client receives a message. |
| [WebSocket_OnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onerrorcallback) onError | Pointer to the callback invoked when the WebSocket client receives an error message. |
| [WebSocket_OnCloseCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onclosecallback) onClose | Pointer to the callback invoked when the WebSocket client receives a **close** message. |
| [WebSocket_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-requestoptions) requestOptions | Options of the connection request. |
