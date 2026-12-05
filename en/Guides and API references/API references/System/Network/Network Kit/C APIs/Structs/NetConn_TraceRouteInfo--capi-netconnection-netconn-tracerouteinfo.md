---
title: "NetConn_TraceRouteInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-tracerouteinfo
fileName: capi-netconnection-netconn-tracerouteinfo
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetConn_TraceRouteInfo

```
typedef struct NetConn_TraceRouteInfo {...} NetConn_TraceRouteInfo
```

#### Overview

Defines the trace route information.

**Since**: 20

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t jumpNo | Number of hops. |
| char address[[NETCONN_MAX_STR_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros)] | Host name or address. |
| uint32_t rtt[[NETCONN_MAX_RTT_NUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros)] | Round-trip time (in ms), including the maximum, minimum, average, and standard deviation. |
