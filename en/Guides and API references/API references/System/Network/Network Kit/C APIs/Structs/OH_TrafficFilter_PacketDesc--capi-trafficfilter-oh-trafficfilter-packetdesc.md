---
title: "OH_TrafficFilter_PacketDesc"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdesc
fileName: capi-trafficfilter-oh-trafficfilter-packetdesc
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_PacketDesc

```
typedef struct OH_TrafficFilter_PacketDesc {...} OH_TrafficFilter_PacketDesc
```

#### Overview

Describes a packet descriptor.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t packetId | Packet ID, which is allocated by the kernel when the packet arrives at netfilter (Network Filter). |
| uint8_t protocol | Protocol type. |
| [OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) srcIp | Source IP address, which supports IPv4 and IPv6. |
| uint16_t srcPort | Source port. |
| [OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) dstIp | Destination IP address, which supports IPv4 and IPv6. |
| uint16_t dstPort | Destination port. |
| uint32_t packetLen | Packet length. |
| uint8_t* data | Pointer to the packet data. The user can modify the data, and the memory is managed by the system. **The pointer is valid only during the callback and must not be accessed after the callback returns.** |
| void* userData | User data, which is used in the callback. |
