---
title: "Handover Mode Setting (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-reporthandovermode-c
fileName: networkboost-reporthandovermode-c
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > Network Handover (Between Multiple Networks) (C/C++)"
updated: "2026-12-02 11:53:06"
---
# Handover Mode Setting (C/C++)

#### Use Case

Your app can call the **SetHandoverMode** API to change the network handover mode between delegation mode and proactive mode. The delegation mode is used by default. In this case, your app can call the **SetHandoverMode** API to set the mode to proactive mode, forbidding the device to initiate handovers by itself. However, in some cases, for example, when the app is switched to the background, the device may still initiate network handovers even if the API is called.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview).

| API | Description |
| --- | --- |
| int32_t HMS_NetworkBoost_SetHandoverMode(NetworkBoost_HandoverMode mode) | Sets the network handover mode for your app. The delegation mode is used by default. |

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
3. Call the **SetHandoverMode** API to set the mode to proactive mode, forbidding the device to initiate handovers by itself.
  ```
  int32_t SetHandoverMode()
  {
      NetworkBoost_HandoverMode mode = NB_MODE_DISCRETION;
      int32_t ret = HMS_NetworkBoost_SetHandoverMode(mode);
      printf("Network handover mode setting result: %d\n", ret);
      return ret;
  }
  ```
