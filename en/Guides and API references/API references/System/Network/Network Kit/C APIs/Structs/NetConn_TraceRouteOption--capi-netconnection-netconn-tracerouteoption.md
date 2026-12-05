---
title: "NetConn_TraceRouteOption"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-tracerouteoption
fileName: capi-netconnection-netconn-tracerouteoption
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetConn_TraceRouteOption

```
typedef struct NetConn_TraceRouteOption {...} NetConn_TraceRouteOption
```

#### Overview

Defines the network trace route options.

**Since**: 20

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t maxJumpNumber | Maximum number of hops in the probe result. The value must be the same as that of **TraceRouteInfo**. The maximum number of hops is 30, which is also the default value. |
| NetConn_PacketsType packetsType | Protocol type of the probe packet. The default value is **NETCONN_PACKETS_ICMP**. |
