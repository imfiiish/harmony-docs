---
title: "WebSocket_Header"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-header
fileName: capi-netstack-websocket-header
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# WebSocket_Header

```
struct WebSocket_Header {...}
```

#### Overview

Defines the linked list node for adding a header to the WebSocket client.

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_websocket_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char *fieldName | Pointer to the field name of a header. |
| const char *fieldValue | Pointer to the field value of a header. |
| struct [WebSocket_Header](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-header) *next | Next pointer to the header linked list. |
