---
title: "NetConn_NetAddr"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netaddr
fileName: capi-netconnection-netconn-netaddr
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# NetConn_NetAddr

```
typedef struct NetConn_NetAddr {...} NetConn_NetAddr
```

#### Overview

Defines network addresses.

**Since**: 11

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t family | Network address family. |
| uint8_t prefixlen | Prefix length. |
| uint8_t port | Port number. |
| char address[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Network address. |
