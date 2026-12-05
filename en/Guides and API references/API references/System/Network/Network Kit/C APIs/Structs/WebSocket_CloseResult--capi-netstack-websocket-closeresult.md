---
title: "WebSocket_CloseResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-closeresult
fileName: capi-netstack-websocket-closeresult
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# WebSocket_CloseResult

```
struct WebSocket_CloseResult {...}
```

#### Overview

Defines the parameters received by the WebSocket client when the server closes the connection.

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_websocket_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t code | Error code. |
| const char *reason | Error cause. |
