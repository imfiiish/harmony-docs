---
title: "NetworkBoost_MultiPathRecommendation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_reco
fileName: network-boost-c-struct-multipath_reco
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetworkBoost_MultiPathRecommendation

#### Overview

Defines multi-network concurrency suggestion information, which is used to deliver notifications of multi-network concurrency suggestion changes after the multi-network concurrency suggestion change event callback is registered.

**Since:** 6.0.2(22)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [NetworkBoost_MultiPathAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_multipathaction) [action](#action) | Multi-network concurrency action that is suggested. |

#### Member Variable Description

#### action

```
NetworkBoost_MultiPathAction NetworkBoost_MultiPathRecommendation::action
```

**Description**

Multi-network concurrency action that is suggested.
