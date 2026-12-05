---
title: "OH_TrafficFilter_IPAddress"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress
fileName: capi-trafficfilter-oh-trafficfilter-ipaddress
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_TrafficFilter_IPAddress

```
typedef struct OH_TrafficFilter_IPAddress {...} OH_TrafficFilter_IPAddress
```

#### Overview

Defines an IP address in binary form, supporting both IPv4 and IPv6.

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

**File to include:** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_IPFamily](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_ipfamily) family | Address family. If **OH_TRAFFICFILTER_IP_FAMILY_UNSPEC** is specified, IPv4 is used by default. **Since:** 26.0.0 |
| uint8_t addr[OH_TRAFFICFILTER_IP_ADDRLEN] | IP address bytes. The bytes must be stored in network byte order. For IPv4, [addr](#member-variables)[0] to [addr](#member-variables)[3] store the IPv4 address, and [addr](#member-variables)[4] to [addr](#member-variables)[15] must be set to **0**. For IPv6, [addr](#member-variables)[0] to [addr](#member-variables)[15] store the IPv6 address. If the bytes do not match the address layout required by [family](#member-variables), the interface that uses this struct returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). **Since:** 26.0.0 |
