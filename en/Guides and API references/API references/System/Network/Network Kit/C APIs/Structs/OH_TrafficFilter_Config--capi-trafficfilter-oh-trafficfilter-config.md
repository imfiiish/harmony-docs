---
title: "OH_TrafficFilter_Config"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-config
fileName: capi-trafficfilter-oh-trafficfilter-config
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_Config

```
typedef struct OH_TrafficFilter_Config {...} OH_TrafficFilter_Config
```

#### Overview

Configuration struct of NFQueue (a packet queuing channel in the Netfilter framework).

Initialization rule: Before calling [OH_TrafficFilter_CreatePacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_createpacketcontroller), the caller must clear this struct to zero (for example, using memset), and then set [size](#member-variables) to the actual size of the struct allocated by the caller, which is usually sizeof(OH_TrafficFilter_Config).

Binary compatibility rule (ABI, that is, application binary interface, which ensures that code compiled by old and new versions can recognize each other's struct layout): The system determines which fields can be safely read based on [size](#member-variables). If [size](#member-variables) is smaller than the minimum size required by the current API, the API returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). If [size](#member-variables) is larger than the size known to the system, the extra fields are ignored.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t size | Actual size of the struct allocated by the caller. |
| uint32_t packetCopyMode | Packet copy mode. For details, see [OH_TrafficFilter_PacketCopyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcopymode). Default value (2) |
| uint32_t packetCopyLen | Length (in bytes) of the packet copied by NFQueue. The value ranges from 0 to 0xFFFF. 0xFFFF indicates copying the entire packet, and other values indicate copying the packet header of the specified length. Default value (0xFFFF) |
| uint32_t nfqueueMaxlen | Maximum queue length (number of packets) of NFQueue. 0 indicates using the system default value (1024). |
| uint32_t nfqueueFlags | NFQueue queue flag. For details, see [OH_TRAFFICFILTER_NFQUEUE_FLAG_FAIL_OPEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros). Default value (1) |
