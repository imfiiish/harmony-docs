---
title: "NetConn_NetCapabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netcapabilities
fileName: capi-netconnection-netconn-netcapabilities
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:19"
---
# NetConn_NetCapabilities

```
typedef struct NetConn_NetCapabilities {...} NetConn_NetCapabilities
```

#### Overview

Defines network capability sets.

**Since**: 11

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t linkUpBandwidthKbps | Uplink bandwidth. |
| uint32_t linkDownBandwidthKbps | Downlink bandwidth. |
| [NetConn_NetCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#netconn_netcap) netCaps[[NETCONN_MAX_CAP_SIZE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros)] | List of network capabilities. |
| int32_t netCapsSize | Actual size of the network capability list. |
| [NetConn_NetBearerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#netconn_netbearertype) bearerTypes[[NETCONN_MAX_BEARER_TYPE_SIZE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros)] | List of bearer types. |
| int32_t bearerTypesSize | Actual size of the bearer type list. |
