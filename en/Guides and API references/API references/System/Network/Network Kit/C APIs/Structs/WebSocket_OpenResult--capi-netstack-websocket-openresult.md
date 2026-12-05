---
title: "WebSocket_OpenResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-openresult
fileName: capi-netstack-websocket-openresult
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# WebSocket_OpenResult

```
struct WebSocket_OpenResult {...}
```

#### Overview

Defines the parameters for the connection success received by the WebSocket client.

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_websocket_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t code | Result code for successful WebSocket client connection. |
| const char *reason | Reason for successful WebSocket client connection. |
