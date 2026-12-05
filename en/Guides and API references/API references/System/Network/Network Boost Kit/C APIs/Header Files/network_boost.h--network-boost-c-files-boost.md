---
title: "network_boost.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-boost
fileName: network-boost-c-files-boost
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:20"
---
# network_boost.h

#### Overview

Declares APIs for network acceleration, and defines basic functions, structs, and constants.

**File to include:** <NetworkBoostKit/network_boost.h>

**Library:** libnetwork_boost.so

**System capability:** SystemCapability.Communication.NetworkBoost.Core

**Since:** 6.0.2(22)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [NetworkBoost_SceneDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-scene_desc) | Defines the description information of a service scenario. |

#### Enums

| Name | Description |
| --- | --- |
| [NetworkBoost_SceneEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_sceneevent){ NB_SCENE_EVENT_ENTER = 0, NB_SCENE_EVENT_UPDATE = 1, NB_SCENE_EVENT_LEAVE = 2 } | Defines the enumeration of service scenario events. |

#### Functions

| Name | Description |
| --- | --- |
| int32_t [HMS_NetworkBoost_SetSceneDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_setscenedesc)([NetworkBoost_SceneDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-scene_desc) sceneDesc) | Sets the service scenario. |
