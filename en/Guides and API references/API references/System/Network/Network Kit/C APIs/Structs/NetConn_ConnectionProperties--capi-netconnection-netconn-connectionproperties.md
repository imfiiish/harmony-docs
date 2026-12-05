---
title: "NetConn_ConnectionProperties"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-connectionproperties
fileName: capi-netconnection-netconn-connectionproperties
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:28"
---
# NetConn_ConnectionProperties

```
typedef struct NetConn_ConnectionProperties {...} NetConn_ConnectionProperties
```

#### Overview

Defines the network connection properties.

**Since**: 11

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char ifaceName[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Network interface name. |
| char domain[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Domain name of the network connection. |
| char tcpBufferSizes[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | TCP buffer size. |
| uint16_t mtu | Maximum transmission unit. |
| [NetConn_NetAddr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netaddr) netAddrList[[NETCONN_MAX_ADDR_SIZE]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Address list. |
| int32_t netAddrListSize | Actual size of the address list. |
| [NetConn_NetAddr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netaddr) dnsList[[NETCONN_MAX_ADDR_SIZE]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | DNS list. |
| int32_t dnsListSize | Actual size of the DNS list. |
| [NetConn_Route](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-route) routeList[[NETCONN_MAX_ROUTE_SIZE]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Route list. |
| int32_t routeListSize | Actual size of the route list. |
| [NetConn_HttpProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-httpproxy) httpProxy | HTTP proxy information. |
