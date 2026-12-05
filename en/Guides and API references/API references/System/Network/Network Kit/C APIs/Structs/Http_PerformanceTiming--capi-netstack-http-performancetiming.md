---
title: "Http_PerformanceTiming"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-performancetiming
fileName: capi-netstack-http-performancetiming
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_PerformanceTiming

```
typedef struct Http_PerformanceTiming {...} Http_PerformanceTiming
```

#### Overview

Defines the HTTP response timing information, which will be collected via [Http_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-response#member-variables).

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double dnsTiming | Time elapsed from the request to the completion of DNS resolution, including domain name resolution and TCP connection. Unit: ms. |
| double tcpTiming | Time elapsed from the request to the completion of the TCP connection. Unit: ms. |
| double tlsTiming | Time elapsed from the request to the completion of the TLS connection. Unit: ms. |
| double firstSendTiming | Time elapsed from the request to the start of sending the first byte. Unit: ms. |
| double firstReceiveTiming | Time elapsed from the request to the receipt of the first byte. Unit: ms. |
| double totalFinishTiming | Time elapsed from the request to the completion of the request. Unit: ms. |
| double redirectTiming | Time elapsed from the request to the completion of all redirect steps. Unit: ms. |
