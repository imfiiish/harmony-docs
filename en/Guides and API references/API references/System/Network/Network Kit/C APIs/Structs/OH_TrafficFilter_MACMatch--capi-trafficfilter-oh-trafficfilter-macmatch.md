---
title: "OH_TrafficFilter_MACMatch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-macmatch
fileName: capi-trafficfilter-oh-trafficfilter-macmatch
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_MACMatch

```
typedef struct OH_TrafficFilter_MACMatch {...} OH_TrafficFilter_MACMatch
```

#### Overview

MAC address matching condition.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool enable | Whether to enable MAC address matching. The value **true** means to enable MAC address matching, and **false** means not to enable it. |
| bool invert | Whether to invert the matching result. The value **true** means to invert the matching result, and **false** means not to invert it. |
| char srcMac[OH_TRAFFICFILTER_MAC_ADDRSTRLEN] | Source MAC address (in the XX:XX:XX:XX:XX:XX format). |
