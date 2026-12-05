---
title: "NetworkBoost_NetworkQos"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos
fileName: network-boost-c-struct-network_qos
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:28"
---
# NetworkBoost_NetworkQos

#### Overview

Defines network quality data that is returned.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_quality.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-quality)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [NetworkBoost_PathType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathtype-1) [pathType](#pathtype) | Type of the path for which the network quality data needs to be returned. |
| uint64_t [linkUpBandwidth](#linkupbandwidth) | Uplink bandwidth, in bit/s. |
| uint64_t [linkDownBandwidth](#linkdownbandwidth) | Downlink bandwidth, in bit/s. |
| uint64_t [linkUpRate](#linkuprate) | Uplink rate, in bit/s. |
| uint64_t [linkDownRate](#linkdownrate) | Downlink rate, in bit/s. |
| uint32_t [rttMs](#rttms) | RTT, which indicates the average RTT of all uplink and downlink TCP data packets on the data path corresponding to **pathType** in a statistical period. The value can be **0** or a positive number, in milliseconds. If no response to a certain TCP request is received within the statistical period, the RTT of that request will not be included for calculating the average RTT. As a result, when the Internet is completely unreachable, the RTT returned is relatively small because no responses to TCP requests are received, creating a mismatch with the actual status. In such cases, you are advised to use the [on('netCapabilitiesChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#onnetcapabilitieschange) method for comprehensive evaluation. |
| uint32_t [linkUpBufferDelayMs](#linkupbufferdelayms) | Uplink air interface buffer delay, in milliseconds. The value is any positive number. |
| uint32_t [linkUpBufferCongestionPercent](#linkupbuffercongestionpercent) | Percentage of the uplink air interface buffer delay to the total buffering time. The value range is [0, 100]. |

#### Member Variable Description

#### linkDownBandwidth

```
uint64_t NetworkBoost_NetworkQos::linkDownBandwidth
```

**Description**

Downlink bandwidth, in bit/s.

#### linkDownRate

```
uint64_t NetworkBoost_NetworkQos::linkDownRate
```

**Description**

Downlink rate, in bit/s.

#### linkUpBandwidth

```
uint64_t NetworkBoost_NetworkQos::linkUpBandwidth
```

**Description**

Uplink bandwidth, in bit/s.

#### linkUpBufferCongestionPercent

```
uint32_t NetworkBoost_NetworkQos::linkUpBufferCongestionPercent
```

**Description**

Percentage of the uplink air interface buffer delay to the total buffering time. The value range is [0, 100].

#### linkUpBufferDelayMs

```
uint32_t NetworkBoost_NetworkQos::linkUpBufferDelayMs
```

**Description**

Uplink air interface buffer delay, in milliseconds. The value is any positive number.

#### linkUpRate

```
uint64_t NetworkBoost_NetworkQos::linkUpRate
```

**Description**

Uplink rate, in bit/s.

#### pathType

```
NetworkBoost_PathType NetworkBoost_NetworkQos::pathType
```

**Description**

Type of the path for which the network quality data needs to be returned.

#### rttMs

```
uint32_t NetworkBoost_NetworkQos::rttMs
```

**Description**

RTT, in milliseconds. The value is any positive number.
