---
title: "OH_TrafficFilter_PacketCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcallback
fileName: capi-trafficfilter-oh-trafficfilter-packetcallback
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_PacketCallback

```
typedef OH_TrafficFilter_PacketDecision (*OH_TrafficFilter_PacketCallback)(
    const OH_TrafficFilter_PacketDesc* packet,
    void* userData
)
```

#### Overview

Defines a pointer to the packet callback.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Parameters

| Name | Description |
| --- | --- |
| [const OH_TrafficFilter_PacketDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdesc)* packet | Pointer to the packet descriptor. |
| void* userData | User data. |

#### Back

| Type | Description |
| --- | --- |
| [OH_TrafficFilter_PacketDecision](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdecision) | Packet processing decision (accept or discard). |
