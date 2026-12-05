---
title: "NetConn_NetHandleList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandlelist
fileName: capi-netconnection-netconn-nethandlelist
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:32"
---
# NetConn_NetHandleList

```
typedef struct NetConn_NetHandleList {...} NetConn_NetHandleList
```

#### Overview

Defines the network list.

**Since**: 11

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) netHandles[[NETCONN_MAX_NET_SIZE]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Network handle list. |
| int32_t netHandleListSize | Actual size of the network handle list. |
