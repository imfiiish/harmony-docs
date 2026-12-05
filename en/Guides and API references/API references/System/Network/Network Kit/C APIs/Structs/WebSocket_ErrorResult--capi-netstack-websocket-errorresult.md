---
title: "WebSocket_ErrorResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-errorresult
fileName: capi-netstack-websocket-errorresult
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# WebSocket_ErrorResult

```
struct WebSocket_ErrorResult {...}
```

#### Overview

Defines the parameters of the connection error from the server for the WebSocket client.

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_websocket_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t errorCode | Error code. |
| const char *errorMessage | Error message. |
