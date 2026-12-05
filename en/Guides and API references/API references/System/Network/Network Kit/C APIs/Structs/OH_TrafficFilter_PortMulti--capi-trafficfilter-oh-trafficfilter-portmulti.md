---
title: "OH_TrafficFilter_PortMulti"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmulti
fileName: capi-trafficfilter-oh-trafficfilter-portmulti
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_PortMulti

```
typedef struct OH_TrafficFilter_PortMulti {...} OH_TrafficFilter_PortMulti
```

#### Overview

Defines the port matching value for multi-port matching.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**Header file:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t portCount | Number of ports in the array. **Since:** 26.0.0 |
| uint16_t ports[OH_TRAFFICFILTER_MAX_MULTI_PORT_COUNT] | Port array. **Since:** 26.0.0 |
