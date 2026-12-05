---
title: "network_boost_quality.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-quality
fileName: network-boost-c-files-quality
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:19"
---
# network_boost_quality.h

#### Overview

Declares APIs for network quality assessment, and defines basic functions, structs, and constants.

**File to include:** <NetworkBoostKit/network_boost_quality.h>

**Library:** libnetwork_boost.so

**System capability:** SystemCapability.Communication.NetworkBoost.Core

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [NetworkBoost_NetworkQos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos) | Defines network quality data that is returned. |
| struct [NetworkBoost_NetworkQosArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos_array) | Defines network quality change details. |
| struct [NetworkBoost_WeakSignalPrediction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-weak_signal_prediction) | Defines weak signal prediction information. |
| struct [NetworkBoost_NetworkScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_scene) | Defines the network scenario change information that is returned. |

#### Macros

| Name | Description |
| --- | --- |
| [NETBOOST_MAX_PATH_NUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#netboost_max_path_num) 4 | Maximum number of paths for which network quality change information can be returned. |
| [NB_BPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#nb_bps) 1 | 1 bit/s. |
| [NB_KBPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#nb_kbps) 1000 | 1 kbit/s. |
| [NB_MBPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#nb_mbps) 1000000 | 1 Mbit/s. |
| [NB_GBPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#nb_gbps) 1000000000 | 1 Gbit/s. |
| [NB_TBPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#nb_tbps) 1000000000000 | 1 Tbit/s. To handle this, utilize the uint64_t data type to prevent overflow. |

#### Types

| Name | Description |
| --- | --- |
| typedef enum [NetworkBoost_RecommendedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_recommendedaction-1) [NetworkBoost_RecommendedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_recommendedaction) | Defines the enumeration of suggested data transmission policies. |
| typedef enum [NetworkBoost_PathType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathtype-1) [NetworkBoost_PathType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathtype) | Defines the enumeration of data path types. |
| typedef enum [NetworkBoost_Scene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_scene-1) [NetworkBoost_Scene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_scene) | Defines the enumeration of network scenario types. |
| typedef enum [NetworkBoost_ServiceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_servicetype-1) [NetworkBoost_ServiceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_servicetype) | Defines the enumeration of app service types. |
| typedef enum [NetworkBoost_QoeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_qoetype-1) [NetworkBoost_QoeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_qoetype) | Defines the enumeration of network quality data types of the app. |
| typedef struct [NetworkBoost_NetworkQos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos) [NetworkBoost_NetworkQos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_networkqos) | Defines network quality data that is returned. |
| typedef struct [NetworkBoost_NetworkQosArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos_array) [NetworkBoost_NetworkQosArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_networkqosarray) | Defines network quality change details. |
| typedef struct [NetworkBoost_WeakSignalPrediction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-weak_signal_prediction) [NetworkBoost_WeakSignalPrediction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_weaksignalprediction) | Defines weak signal prediction information. |
| typedef struct [NetworkBoost_NetworkScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_scene) [NetworkBoost_NetworkScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_networkscene) | Defines the network scenario change information that is returned. |
| typedef void(* [HMS_NetworkBoost_NetQosChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_netqoschange)) ([NetworkBoost_NetworkQosArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_qos_array) *networkQosArray) | Defines the network quality change callback. |
| typedef void(* [HMS_NetworkBoost_NetSceneChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_netscenechange)) ([NetworkBoost_NetworkScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-network_scene) *networkScene) | Defines the network scenario change callback. |

#### Enums

| Name | Description |
| --- | --- |
| [NetworkBoost_RecommendedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_recommendedaction-1) { NB_ACTION_DO_CACHING = 0, NB_ACTION_SUSPEND_DATA = 1, NB_ACTION_DECREASE_DATA = 2, NB_ACTION_INCREASE_DATA = 3, NB_ACTION_KEEP_DATA = 4 } | Defines the enumeration of suggested data transmission policies. |
| [NetworkBoost_PathType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathtype-1) { NB_PATH_CELLULAR_PRIMARY = 0, NB_PATH_CELLULAR_SECONDARY = 1, NB_PATH_WIFI_PRIMARY = 2, NB_PATH_WIFI_SECONDARY = 3 } | Defines the enumeration of data path types. |
| [NetworkBoost_Scene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_scene-1) { NB_SCENE_NORMAL = 0, NB_SCENE_CONGESTION = 1, NB_SCENE_FREQUENT_HANDOVER = 2, NB_SCENE_WEAK_SIGNAL = 3 } | Defines the enumeration of network scenario types. |
| [NetworkBoost_ServiceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_servicetype-1) { NB_SERVICE_DEFAULT = 0, NB_SERVICE_BACKGROUND = 1, NB_SERVICE_REAL_TIME_VOICE = 2, NB_SERVICE_REAL_TIME_VIDEO = 3, NB_SERVICE_CALL_SIGNALING = 4, NB_SERVICE_REAL_TIME_GAME = 5, NB_SERVICE_NORMAL_GAME = 6, NB_SERVICE_SHORT_VIDEO = 7, NB_SERVICE_LONG_VIDEO = 8, NB_SERVICE_LIVE_STREAMING_ANCHOR = 9, NB_SERVICE_LIVE_STREAMING_WATCHER = 10, NB_SERVICE_DOWNLOAD = 11, NB_SERVICE_UPLOAD = 12, NB_SERVICE_BROWSER = 13, NB_SERVICE_TRANSACTION = 14, NB_SERVICE_DETECTION = 15, NB_SERVICE_CLOUDSERVICE = 16, NB_SERVICE_VOICE_CONFERENCE = 17, NB_SERVICE_VIDEO_CONFERENCE = 18, NB_SERVICE_NAVIGATION = 19, NB_SERVICE_SECKILL_SERVICE = 20, NB_SERVICE_LOGIN = 21, NB_SERVICE_AUDIO = 22, NB_SERVICE_SHOPPING = 23 } | Defines the enumeration of app service types. |
| [NetworkBoost_QoeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_qoetype-1) { NB_QOE_GOOD = 0, NB_QOE_BAD_UNKNOWN = 1, NB_QOE_BAD_SERVER_ERROR = 2, NB_QOE_BAD_NO_DATA = 3, NB_QOE_BAD_PACKET_LOST = 4, NB_QOE_BAD_PACKET_OUT_OF_ORDER = 5, NB_QOE_BAD_HIGH_JITTER = 6, NB_QOE_BAD_HIGH_LATENCY = 7 } | Defines the enumeration of network quality data types of the app. |

#### Functions

| Name | Description |
| --- | --- |
| int32_t [HMS_NetworkBoost_RegisterNetQosCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_registernetqoscallback) ([HMS_NetworkBoost_NetQosChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_netqoschange) callback, uint32_t *callbackId) | Registers the network quality information callback. |
| int32_t [HMS_NetworkBoost_UnregisterNetQosCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_unregisternetqoscallback) (uint32_t callbackId) | Unregisters the network quality information callback. |
| int32_t [HMS_NetworkBoost_RegisterNetSceneCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_registernetscenecallback) ([HMS_NetworkBoost_NetSceneChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_netscenechange) callback, uint32_t *callbackId) | Registers the network scenario change callback. |
| int32_t [HMS_NetworkBoost_UnregisterNetSceneCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_unregisternetscenecallback) (uint32_t callbackId) | Unregisters the network scenario change callback. |
| int32_t [HMS_NetworkBoost_ReportQoe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_reportqoe) ([NetworkBoost_ServiceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_servicetype-1) serviceType, [NetworkBoost_QoeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_qoetype-1) qoeType) | Reports app data transmission quality. |
