---
title: "NetConn_ProbeResultInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-proberesultinfo
fileName: capi-netconnection-netconn-proberesultinfo
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# NetConn_ProbeResultInfo

```
typedef struct NetConn_ProbeResultInfo {...} NetConn_ProbeResultInfo
```

#### Overview

Defines the probe result.

**Since**: 20

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t lossRate | Packet loss rate, in percentage. The value **100** indicates 100% packet loss, and the value **50** indicates 50% packet loss. |
| uint32_t rtt[NETCONN_MAX_RTT_NUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#macros) | Latency result (in ms), including the minimum, maximum, average, and standard deviation. |
