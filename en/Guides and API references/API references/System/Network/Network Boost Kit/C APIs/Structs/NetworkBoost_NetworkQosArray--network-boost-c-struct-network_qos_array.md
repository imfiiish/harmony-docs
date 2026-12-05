---
title: "NetworkBoost_NetworkQosArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos_array
fileName: network-boost-c-struct-network_qos_array
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:32"
---
# NetworkBoost_NetworkQosArray

#### Overview

Defines network quality change details.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_quality.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-quality)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| uint32_t [pathNum](#pathnum) | Number of paths in network quality information. The value range is [1, 4]. |
| [NetworkBoost_NetworkQos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos) [networkQos](#networkqos) [[NETBOOST_MAX_PATH_NUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#netboost_max_path_num)] | Network quality information of multiple paths. Each record indicates the network quality information of a specific path. The value range is [0, pathNum-1]. |

#### Member Variable Description

#### networkQos

```
NetworkBoost_NetworkQos NetworkBoost_NetworkQosArray::networkQos[NETBOOST_MAX_PATH_NUM]
```

**Description**

Network quality information of multiple paths. Each record indicates the network quality information of a specific path. The value range is [0, pathNum-1].

#### pathNum

```
uint32_t NetworkBoost_NetworkQosArray::pathNum
```

**Description**

Number of paths in network quality information. The value range is [1, 4].
