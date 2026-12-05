---
title: "NetworkBoost_MultiPathQuota"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_quota
fileName: network-boost-c-struct-multipath_quota
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# NetworkBoost_MultiPathQuota

#### Overview

Defines the quota information of multi-network concurrency for an app, including the used and remaining quotas.

**Since:** 6.0.2(22)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [NetworkBoost_MultiPathQuotaInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_quotainfo) [used](#used) | Used quota information of an app. |
| [NetworkBoost_MultiPathQuotaInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_quotainfo) [remaining](#remaining) | Remaining quota information of an app. |

#### Member Variable Description

#### used

```
NetworkBoost_MultiPathQuotaInfo NetworkBoost_MultiPathQuota::used
```

**Description**

Used quota information of an app.

#### remaining

```
NetworkBoost_MultiPathQuotaInfo NetworkBoost_MultiPathQuota::remaining
```

**Description**

Remaining quota information of an app.
