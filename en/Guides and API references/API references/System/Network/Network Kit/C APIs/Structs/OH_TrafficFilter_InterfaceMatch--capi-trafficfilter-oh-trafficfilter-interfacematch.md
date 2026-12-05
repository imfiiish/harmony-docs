---
title: "OH_TrafficFilter_InterfaceMatch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch
fileName: capi-trafficfilter-oh-trafficfilter-interfacematch
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_InterfaceMatch

```
typedef struct OH_TrafficFilter_InterfaceMatch {...} OH_TrafficFilter_InterfaceMatch
```

#### Overview

Defines the interface match condition.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool enabled | Whether to enable interface match. The value **true** means to enable interface match, and **false** means not to enable interface match. **Since:** 26.0.0 |
| bool invert | Whether to invert the match result. The value **true** means to invert the match result, and **false** means not to invert the match result. **Since:** 26.0.0 |
| bool isPrefix | Whether to match the interface name by prefix. The value **true** means to match by prefix, and **false** means not to match by prefix. **Since:** 26.0.0 |
| char ifName[OH_TRAFFICFILTER_IFNAMSIZ] | Interface name. The string must be UTF-8 encoded and NULL-terminated. The buffer capacity is [OH_TRAFFICFILTER_IFNAMSIZ](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros) bytes, including the terminating NULL character. Therefore, the maximum length of the interface name is [OH_TRAFFICFILTER_IFNAMSIZ](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros) - 1 bytes, excluding the terminating NULL character. If [enabled](#member-variables) is **true**, the string cannot be empty. If the string is not NULL-terminated within [OH_TRAFFICFILTER_IFNAMSIZ](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros) bytes, or its length exceeds [OH_TRAFFICFILTER_IFNAMSIZ](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros) - 1 bytes, the API that uses this struct returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). If [enabled](#member-variables) is **false**, this field is ignored. It is recommended to set the entire buffer to zero when interface match is disabled. **Since:** 26.0.0 |
