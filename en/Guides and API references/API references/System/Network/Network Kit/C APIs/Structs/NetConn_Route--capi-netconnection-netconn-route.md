---
title: "NetConn_Route"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-route
fileName: capi-netconnection-netconn-route
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:24"
---
# NetConn_Route

```
typedef struct NetConn_Route {...} NetConn_Route
```

#### Overview

Defines the route configuration.

**Since**: 11

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char iface[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Network interface. |
| [NetConn_NetAddr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netaddr) destination | Destination address. |
| [NetConn_NetAddr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netaddr) gateway | Gateway IP address. |
| int32_t hasGateway | Whether a gateway exists. |
| int32_t isDefaultRoute | Whether the default route is used. |
