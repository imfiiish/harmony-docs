---
title: "OH_TrafficFilter_IPMatch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch
fileName: capi-trafficfilter-oh-trafficfilter-ipmatch
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_IPMatch

```
typedef struct OH_TrafficFilter_IPMatch {...} OH_TrafficFilter_IPMatch
```

#### Overview

Defines the IP match condition.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_IPMatchType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_ipmatchtype) type | Match type. |
| bool invert | Whether to invert the match result. |
| union value | Match rule. ([OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) single, [OH_TrafficFilter_IPCidr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipcidr) cidr, [OH_TrafficFilter_IPRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-iprange) range, [OH_TrafficFilter_IPMulti](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmulti) multi) |
