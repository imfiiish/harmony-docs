---
title: "NetworkBoost_MultiPathQuotaInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_quotainfo
fileName: network-boost-c-struct-multipath_quotainfo
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetworkBoost_MultiPathQuotaInfo

#### Overview

Defines the quota information of multi-network concurrency, including the number of quota sessions and quota duration.

**Since:** 6.0.2(22)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| uint16_t [count](#count) | Number of quota sessions. |
| uint16_t [duration](#duration) | Quota duration, in seconds. |

#### Member Variable Description

#### count

```
uint16_t NetworkBoost_MultiPathQuotaInfo::count
```

**Description**

Number of quota sessions.

#### duration

```
uint16_t NetworkBoost_MultiPathQuotaInfo::duration
```

**Description**

Quota duration, in seconds.
