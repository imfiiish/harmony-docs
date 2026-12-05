---
title: "OH_TrafficFilter_IPCidr"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipcidr
fileName: capi-trafficfilter-oh-trafficfilter-ipcidr
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_IPCidr

```
typedef struct OH_TrafficFilter_IPCidr {...} OH_TrafficFilter_IPCidr
```

#### Overview

Defines the IP match value for Classless Inter-Domain Routing (CIDR) matching.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) base | Base IP address of the CIDR block. **Since:** 26.0.0 |
| uint8_t prefixLen | CIDR prefix length, which indicates the number of leading 1 bits in the network mask (for example, **24** indicates the subnet mask 255.255.255.0). **Since:** 26.0.0 |
