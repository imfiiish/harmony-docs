---
title: "OH_TrafficFilter_PortMatch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch
fileName: capi-trafficfilter-oh-trafficfilter-portmatch
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_PortMatch

```
typedef struct OH_TrafficFilter_PortMatch {...} OH_TrafficFilter_PortMatch
```

#### Overview

Defines the port match condition.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_PortMatchType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_portmatchtype) type | Match type. **Since:** 26.0.0 |
| bool invert | Whether to invert the match result. The value **true** means to invert the match result, and **false** means not to invert the match result. **Since:** 26.0.0 |
| union value | Matching rule. (uint16_t single, [OH_TrafficFilter_PortRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portrange) range, [OH_TrafficFilter_PortMulti](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmulti) multi) |
