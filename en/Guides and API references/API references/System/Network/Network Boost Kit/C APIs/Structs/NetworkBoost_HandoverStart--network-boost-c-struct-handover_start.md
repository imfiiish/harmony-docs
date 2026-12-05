---
title: "NetworkBoost_HandoverStart"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_start
fileName: network-boost-c-struct-handover_start
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:24"
---
# NetworkBoost_HandoverStart

#### Overview

Defines the information about the start of network handover. This struct is used to configure parameters when network handover (such as between Wi-Fi and cellular network or between primary and secondary SIM cards) starts. Its main purpose is to set the handover timeout interval and the recommended packet transmission rate for the link used before handover, ensuring stability and efficiency during the handover.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| uint32_t [expires](#expires) | Timeout interval of the entire network handover process, in seconds. The value can be any positive integer or **0**. |
| [NetworkBoost_DataSpeedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-data_speed_action) [dataSpeedAction](#dataspeedaction) | Recommended packet transmission rate for the link before handover. |

#### Member Variable Description

#### dataSpeedAction

```
NetworkBoost_DataSpeedAction NetworkBoost_HandoverStart::dataSpeedAction
```

**Description**

Recommended packet transmission rate for the link before handover.

#### expires

```
uint32_t NetworkBoost_HandoverStart::expires
```

**Description**

Timeout interval of the entire network handover process, in seconds. The value can be any positive integer or **0**.
