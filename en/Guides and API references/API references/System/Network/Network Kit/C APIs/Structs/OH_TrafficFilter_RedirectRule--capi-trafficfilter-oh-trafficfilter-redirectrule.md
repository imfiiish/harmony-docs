---
title: "OH_TrafficFilter_RedirectRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirectrule
fileName: capi-trafficfilter-oh-trafficfilter-redirectrule
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_RedirectRule

```
typedef struct OH_TrafficFilter_RedirectRule {...} OH_TrafficFilter_RedirectRule
```

#### Overview

Defines the traffic redirection rule. Defines a TCP traffic redirection rule to redirect matching traffic to a specified proxy server.

Initialization rule: Before calling [OH_TrafficFilter_AddRedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addredirectrule), the caller must clear this struct to zero (for example, using **memset**), and then set [size](#member-variables) to the actual size of the struct allocated by the caller, usually **sizeof(OH_TrafficFilter_RedirectRule)**.

Binary compatibility rule (ABI, that is, application binary interface, which ensures that code compiled by old and new versions can recognize each other's struct layout): The system determines which fields can be safely read based on [size](#member-variables). If [size](#member-variables) is smaller than the minimum size required by the current API, the API returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). If [size](#member-variables) is larger than the size known to the system, the extra fields are ignored.

Failure rule: If [OH_TrafficFilter_AddRedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addredirectrule) returns an error, it is not guaranteed that the rule has been added or taken effect. The caller should check the return value before assuming that the rule has taken effect.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t size | Actual size of the struct allocated by the caller. **Since:** 26.0.0 |
| uint32_t priority | Priority. A smaller value indicates a higher priority. The rule is the same as that of the packet filter. **Since:** 26.0.0 |
| [OH_TrafficFilter_HookPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_hookpoint) hookPoint | Hook point, which specifies where the rule takes effect in the network protocol stack. Only **PREROUTING** and **OUTPUT** are supported. For details, see [OH_TrafficFilter_HookPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_hookpoint). **Since:** 26.0.0 |
| uint8_t protocol | Protocol, fixed to TCP=6. **Since:** 26.0.0 |
| [OH_TrafficFilter_IPMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch) srcIp | Source IP matching condition. **Since:** 26.0.0 |
| [OH_TrafficFilter_PortMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch) srcPort | Source port matching condition. **Since:** 26.0.0 |
| [OH_TrafficFilter_IPMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch) dstIp | Destination IP matching condition. **Since:** 26.0.0 |
| [OH_TrafficFilter_PortMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch) dstPort | Destination port matching condition. **Since:** 26.0.0 |
| [OH_TrafficFilter_InterfaceMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch) inInterface | Inbound interface matching condition. **Since:** 26.0.0 |
| [OH_TrafficFilter_InterfaceMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch) outInterface | Outbound interface matching condition. **Since:** 26.0.0 |
| uint32_t uidStart | Start value of the app UID range. The value range is [0, UINT32_MAX], where **UINT32_MAX** indicates any UID. **Since:** 26.0.0 |
| uint32_t uidEnd | End value of the app UID range. The value range is [0, UINT32_MAX], where **UINT32_MAX** indicates any UID. Generally, this value must be greater than or equal to **uidStart** (the start value of the app UID range). **Since:** 26.0.0 |
| [OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) proxyIp | IP address of the proxy server. Both IPv4 and IPv6 are supported. **Since:** 26.0.0 |
| uint16_t proxyPort | Port of the proxy server. **Since:** 26.0.0 |
