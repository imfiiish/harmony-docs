---
title: "NetworkBoost_NetworkScene"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_scene
fileName: network-boost-c-struct-network_scene
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:33"
---
# NetworkBoost_NetworkScene

#### Overview

Defines the network scenario change information that is returned.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_quality.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-quality)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [NetworkBoost_PathType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathtype-1) [pathType](#pathtype) | Type of the data path for which the network scenario data needs to be returned. |
| [NetworkBoost_Scene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_scene-1) [scene](#scene) | Network scenario type. |
| [NetworkBoost_RecommendedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_recommendedaction-1) [recommendedAction](#recommendedaction) | Recommended data transmission policy. |
| [NetworkBoost_WeakSignalPrediction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-weak_signal_prediction) [weakSignalPrediction](#weaksignalprediction) | Weak signal prediction information. |

#### Member Variable Description

#### pathType

```
NetworkBoost_PathType NetworkBoost_NetworkScene::pathType
```

**Description**

Type of the data path for which the network scenario data needs to be returned.

#### recommendedAction

```
NetworkBoost_RecommendedAction NetworkBoost_NetworkScene::recommendedAction
```

**Description**

Recommended data transmission policy.

#### scene

```
NetworkBoost_Scene NetworkBoost_NetworkScene::scene
```

**Description**

Network scenario type.

#### weakSignalPrediction

```
NetworkBoost_WeakSignalPrediction NetworkBoost_NetworkScene::weakSignalPrediction
```

**Description**

Weak signal prediction information.
