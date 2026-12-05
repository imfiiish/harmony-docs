---
title: "OH_TrafficFilter_PacketCopyMode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcopymode
fileName: capi-trafficfilter-oh-trafficfilter-packetcopymode
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_PacketCopyMode

```
typedef enum OH_TrafficFilter_PacketCopyMode {...} OH_TrafficFilter_PacketCopyMode
```

#### Overview

Enumerates the packet copy modes.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Value

| Name | Description |
| --- | --- |
| OH_TRAFFICFILTER_COPY_MODE_META = 0 | Copies only the metadata (without copying the packet data). |
| OH_TRAFFICFILTER_COPY_MODE_HEADER = 1 | Copies only the packet header (specified by packetCopyLen). |
| OH_TRAFFICFILTER_COPY_MODE_FULL = 2 | Copies the entire packet. |
| OH_TRAFFICFILTER_COPY_MODE_MAXLEN = 3 | Copies the packet of the specified maximum length. |
