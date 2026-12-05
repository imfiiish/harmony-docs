---
title: "OH_TrafficFilter_FilterRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-filterrule
fileName: capi-trafficfilter-oh-trafficfilter-filterrule
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_FilterRule

```
typedef struct OH_TrafficFilter_FilterRule {...} OH_TrafficFilter_FilterRule
```

#### Overview

Packet filtering rule. The conditions within a single OH_TrafficFilter_FilterRule struct are in a logical AND relationship, and multiple rules added to the same OH_TrafficFilter_PacketController are in a logical OR relationship.

Initialization rule: Before calling [OH_TrafficFilter_AddPacketRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addpacketrule), the caller must clear this struct to zero (for example, using **memset**), and then set [size](#member-variables) to the actual size of the struct allocated by the caller, usually **sizeof(OH_TrafficFilter_FilterRule)**.

Binary compatibility rule (ABI, that is, application binary interface, which ensures that code compiled by old and new versions can recognize each other's struct layout): The system determines which fields can be safely read based on [size](#member-variables). If [size](#member-variables) is smaller than the minimum size required by the current API, the API returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). If [size](#member-variables) is larger than the size known to the system, the extra fields are ignored.

Failure rule: If [OH_TrafficFilter_AddPacketRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addpacketrule) returns an error, it is not guaranteed that the rule has been added or taken effect. The caller should check the return value before assuming that the rule has taken effect.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t size | Actual size of the struct allocated by the caller. |
| uint32_t priority | Priority. A smaller value indicates a higher priority. |
| [OH_TrafficFilter_HookPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_hookpoint) hookPoint | Hook point. Rules are added to the chain of different hook points. |
| uint8_t protocol | Protocol type. 0 indicates no restriction, 6 indicates TCP, and 17 indicates UDP. |
| [OH_TrafficFilter_IPMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch) srcIp | Source IP match condition. |
| [OH_TrafficFilter_PortMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch) srcPort | Source port match condition. |
| [OH_TrafficFilter_IPMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch) dstIp | Destination IP match condition. |
| [OH_TrafficFilter_PortMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch) dstPort | Destination port match condition. |
| [OH_TrafficFilter_InterfaceMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch) inInterface | Inbound interface match condition. |
| [OH_TrafficFilter_InterfaceMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch) outInterface | Outbound interface match condition. |
| uint32_t uidStart | Start value of the application UID range. UINT32_MAX indicates any value. |
| uint32_t uidEnd | End value of the application UID range. UINT32_MAX indicates any value. |
| [OH_TrafficFilter_MACMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-macmatch) macMatch | MAC address match condition. Only the source MAC address is matched. |
| [OH_TrafficFilter_TCPFlagsMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-tcpflagsmatch) tcpFlagsMatch | TCP flags match condition. It is valid only for the TCP protocol. |
| [OH_TrafficFilter_ConntrackMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-conntrackmatch) conntrackMatch | Connection tracking match condition. |
