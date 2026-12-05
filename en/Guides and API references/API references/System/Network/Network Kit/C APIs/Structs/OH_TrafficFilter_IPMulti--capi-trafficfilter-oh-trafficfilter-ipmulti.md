---
title: "OH_TrafficFilter_IPMulti"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmulti
fileName: capi-trafficfilter-oh-trafficfilter-ipmulti
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_IPMulti

```
typedef struct OH_TrafficFilter_IPMulti {...} OH_TrafficFilter_IPMulti
```

#### Overview

Defines the IP match value for multi-IP matching.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**Header file:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t ipCount | Number of IP addresses in the array. |
| [OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) ips[OH_TRAFFICFILTER_MAX_MULTI_IP_COUNT] | Array of IP addresses. |
