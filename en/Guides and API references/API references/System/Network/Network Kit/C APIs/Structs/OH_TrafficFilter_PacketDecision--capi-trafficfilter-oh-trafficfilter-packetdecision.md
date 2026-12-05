---
title: "OH_TrafficFilter_PacketDecision"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdecision
fileName: capi-trafficfilter-oh-trafficfilter-packetdecision
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_PacketDecision

```
typedef enum OH_TrafficFilter_PacketDecision {...} OH_TrafficFilter_PacketDecision
```

#### Overview

Enumerates the packet processing decision types.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Value

| Name | Description |
| --- | --- |
| OH_TRAFFICFILTER_DECISION_ACCEPT = 0 | Accepts the packet. |
| OH_TRAFFICFILTER_DECISION_DROP | Drops the packet. |
