---
title: "WebSocket_CloseOption"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-closeoption
fileName: capi-netstack-websocket-closeoption
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# WebSocket_CloseOption

```
struct WebSocket_CloseOption {...}
```

#### Overview

Defines the parameters for proactively closing a WebSocket client connection.

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_websocket_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t code | Error code. |
| const char *reason | Error cause. |
