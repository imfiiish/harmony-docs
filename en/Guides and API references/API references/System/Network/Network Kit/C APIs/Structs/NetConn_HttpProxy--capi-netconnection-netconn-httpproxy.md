---
title: "NetConn_HttpProxy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-httpproxy
fileName: capi-netconnection-netconn-httpproxy
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:27"
---
# NetConn_HttpProxy

```
typedef struct NetConn_HttpProxy {...} NetConn_HttpProxy
```

#### Overview

Defines the proxy configuration.

**Since**: 11

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char host[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Host name. |
| char exclusionList[[NETCONN_MAX_EXCLUSION_SIZE]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) [[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Exclusion list of proxy servers. |
| int32_t exclusionListSize | Actual size of the exclusion list. |
| uint16_t port | Port number. |
