---
title: "OH_TrafficFilter_ConntrackMatch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-conntrackmatch
fileName: capi-trafficfilter-oh-trafficfilter-conntrackmatch
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_ConntrackMatch

```
typedef struct OH_TrafficFilter_ConntrackMatch {...} OH_TrafficFilter_ConntrackMatch
```

#### Overview

Connection tracking match condition.

**Since:** 26.0.1

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool enable | Whether to enable connection tracking matching. The value **true** means to enable connection tracking matching, and **false** means the opposite. |
| uint8_t stateMask | Connection state. |
