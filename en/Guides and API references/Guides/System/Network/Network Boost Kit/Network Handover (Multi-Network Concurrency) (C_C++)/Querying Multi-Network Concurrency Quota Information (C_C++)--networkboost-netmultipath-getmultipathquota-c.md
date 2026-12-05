---
title: "Querying Multi-Network Concurrency Quota Information (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-netmultipath-getmultipathquota-c
fileName: networkboost-netmultipath-getmultipathquota-c
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > Network Handover (Multi-Network Concurrency) (C/C++)"
updated: "2026-12-02 11:53:15"
---
# Querying Multi-Network Concurrency Quota Information (C/C++)

Starting from version 6.0.2(22), this kit supports query of multi-network concurrency quota information.

#### Use Case

Since multi-network concurrency for network acceleration is governed by quotas, your app can obtain the remaining quota information and allocate the number of acceleration sessions and acceleration duration accordingly. The quota information is updated every 24 hours. If the quota (number of sessions or duration) is used up, access to multi-network concurrency will be restricted, and an error code will be returned. The quota will be re-allocated 24 hours later.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview).

| API | Description |
| --- | --- |
| int32_t HMS_NetworkBoost_GetMultiPathQuotaStats(NetworkBoost_MultiPathQuota *quota) | Obtains the quota information of multi-network concurrency, including the used and remaining quotas. |

#### Development Procedure

1. Import the Network Boost Kit module.
  ```
  #include "NetworkBoostKit/network_boost_handover.h"
  #include <cstdio>
  ```
2. Add the following library to the **CMakeLists.txt** file. For details, please refer to [Preparations for C API Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-preparations#preparations-for-c-api-development).
  ```
  libnetwork_boost.so
  ```
3. Call the **GetMultiPathQuotaStats** API to obtain multi-network concurrency quota information.
  ```
  int32_t GetMultiPathQuotaStats()
  {
      NetworkBoost_MultiPathQuota quota = { 0 };
      int32_t ret = HMS_NetworkBoost_GetMultiPathQuotaStats(&quota);
      printf("Result of obtaining multi-network concurrency quota information: %d\n", ret);
      printf("Used quota duration of multi-network concurrency: %d\n", quota.used.duration);
      printf("Used quota sessions of multi-network concurrency: %d\n", quota.used.count);
      printf("Remaining quota duration of multi-network concurrency: %d\n", quota.remaining.duration);
      printf("Remaining quota sessions of multi-network concurrency: %d\n", quota.remaining.count);
      return ret;
  }
  ```
