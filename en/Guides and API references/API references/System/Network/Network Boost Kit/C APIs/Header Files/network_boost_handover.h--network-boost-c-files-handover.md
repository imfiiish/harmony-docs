---
title: "network_boost_handover.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover
fileName: network-boost-c-files-handover
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:07"
---
# network_boost_handover.h

#### Overview

Declares APIs for network handover, and defines basic functions, structs, and constants.

**File to include:** <NetworkBoostKit/network_boost_handover.h>

**Library:** libnetwork_boost.so

**System capability:** SystemCapability.Communication.NetworkBoost.Core

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [NetworkBoost_DataSpeedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-data_speed_action) | Defines the recommended packet transmission rate. |
| struct [NetworkBoost_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-net_handle) | Defines the handle of the data network. |
| struct [NetworkBoost_HandoverStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_start) | Defines the information about the start of network handover. |
| struct [NetworkBoost_HandoverComplete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_complete) | Defines the information about the end of network handover. |
| struct [HMS_NetworkBoost_HandoverCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_callback) | Callback used to return the details about the start and end of a network handover. |
| struct [NetworkBoost_MultiPathQuotaInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_quotainfo) | Defines multi-network concurrency quota information. |
| struct [NetworkBoost_MultiPathQuota](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_quota) | Defines the quota usage information for multi-network concurrency. |
| struct [NetworkBoost_MultiPathRequestResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_req_result) | Defines the multi-network concurrency request result. |
| struct [NetworkBoost_MultiPathStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_statechange) | Defines multi-network concurrency status information. |
| struct [NetworkBoost_MultiPathRecommendation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_reco) | Defines multi-network concurrency suggestion information. |

#### Types

| Name | Description |
| --- | --- |
| typedef enum [NetworkBoost_DataSpeedSimpleAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_dataspeedsimpleaction-1) [NetworkBoost_DataSpeedSimpleAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_dataspeedsimpleaction) | Defines the enumeration of simple suggested packet transmission policies. |
| typedef enum [NetworkBoost_ErrorResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_errorresult-1) [NetworkBoost_ErrorResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_errorresult) | Defines the enumeration of network handover results. |
| typedef enum [NetworkBoost_ReEstAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_reestaction-1) [NetworkBoost_ReEstAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_reestaction) | Defines the enumeration of link re-establishment types. |
| typedef struct [NetworkBoost_DataSpeedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-data_speed_action) [NetworkBoost_DataSpeedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_dataspeedaction) | Defines the recommended packet transmission rate. |
| typedef struct [NetworkBoost_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-net_handle) [NetworkBoost_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_nethandle) | Defines the handle of the data network. |
| typedef struct [NetworkBoost_HandoverStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_start) [NetworkBoost_HandoverStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_handoverstart) | Defines the information about the start of network handover. |
| typedef struct [NetworkBoost_HandoverComplete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_complete) [NetworkBoost_HandoverComplete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_handovercomplete) | Defines the information about the end of network handover. |
| typedef enum [NetworkBoost_HandoverMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_handovermode-1) [NetworkBoost_HandoverMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_handovermode) | Defines the enumeration of network handover modes. |
| typedef void(* [HMS_NetworkBoost_OnHandoverStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onhandoverstart)) ([NetworkBoost_HandoverStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_start) *handoverStart) | Defines the callback prototype triggered when the network handover starts. |
| typedef void(* [HMS_NetworkBoost_OnHandoverComplete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onhandovercomplete)) ([NetworkBoost_HandoverComplete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_complete) *handoverComplete) | Defines the callback prototype triggered when the network handover ends. |
| typedef struct [HMS_NetworkBoost_HandoverCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_callback) [HMS_NetworkBoost_HandoverCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_handovercallback) | Callback used to return the details about the start and end of a network handover. |
| typedef void (* [HMS_NetworkBoost_OnMultiPathRequestResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onmultipathrequestresult))([NetworkBoost_MultiPathRequestResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_req_result)* result) | Defines the callback prototype for multi-network concurrency request results. |
| typedef void (* [HMS_NetworkBoost_OnMultiPathStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onmultipathstatechange))([NetworkBoost_MultiPathStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_statechange)* multiPathState) | Defines the callback prototype for multi-network concurrency status changes. |
| typedef void (* [HMS_NetworkBoost_OnMultiPathRecommendation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onmultipathrecommendation))([NetworkBoost_MultiPathRecommendation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_reco)* recommendation) | Defines the callback prototype for multi-network concurrency suggestion changes. |

#### Enums

| Name | Description |
| --- | --- |
| [NetworkBoost_DataSpeedSimpleAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_dataspeedsimpleaction-1) { NB_SIMPLEACTION_SUSPEND_DATA = 1, NB_SIMPLEACTION_DECREASE_DATA = 2, NB_SIMPLEACTION_INCREASE_DATA = 3, NB_SIMPLEACTION_KEEP_DATA = 4 } | Defines the enumeration of simple suggested packet transmission policies. |
| [NetworkBoost_ErrorResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_errorresult-1) { NB_ERROR_NONE = 0, NB_ERROR_HANDOVER_TIMEOUT = 1, NB_ERROR_NEW_PATH_ACTIVATION_FAILED = 2, NB_ERROR_ABORT = 3 } | Defines the enumeration of network handover results. |
| [NetworkBoost_ReEstAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_reestaction-1) { NB_REEST_DEFAULT = 0, NB_REEST_QUERY_DNS = 1, NB_REEST_CHANGE_REMOTE_IP = 2, NB_REEST_CHANGE_IP_VERSION = 3, NB_NO_EST = 4 } | Defines the enumeration of link re-establishment types. |
| [NetworkBoost_HandoverMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_handovermode-1) { NB_MODE_DELEGATION = 0, NB_MODE_DISCRETION = 1 } | Defines the enumeration of network handover modes. |
| [NetworkBoost_PathState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathstate){ NB_PATH_IDLE = 0, NB_PATH_CONNECTED = 1, NB_PATH_SUSPENDED = 2 } | Defines the enumeration for the status of a data path other than the default path in multi-network concurrency. |
| [NetworkBoost_MultiPathErrorResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_multipatherrorresult){ NB_MULTIPATH_ERROR_NONE = 0,NB_MULTIPATH_ERROR_NETWORK_REFUSED = 1, NB_MULTIPATH_ERROR_TIMEOUT = 2, NB_MULTIPATH_ERROR_LOCAL = 3 } | Defines the enumeration of multi-network concurrency initiation results. |
| [NetworkBoost_MultiPathChangeCause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_multipathchangecause){ NB_MULTIPATH_CAUSE_REQUEST_NORMAL = 0, NB_MULTIPATH_CAUSE_RELEASE_NORMAL = 50, NB_MULTIPATH_CHANGE_CAUSE_RELEASE_NETWORK = 51, NB_MULTIPATH_CHANGE_CAUSE_RELEASE_USER_REFUSED = 52, NB_MULTIPATH_CAUSE_RELEASE_NO_QUOTA = 53, NB_MULTIPATH_CAUSE_RELEASE_POWER_CONSUMPTION = 54, NB_MULTIPATH_CHANGE_CAUSE_RELEASE_INSUFFICIENT_TRAFFIC = 55, NB_MULTIPATH_CHANGE_CAUSE_RELEASE_CONFLICT = 56, NB_MULTIPATH_CHANGE_CAUSE_RELEASE_SYS_FUSING = 57, NB_MULTIPATH_CHANGE_CAUSE_RELEASE_SYS_DEFAULT = 99, NB_MULTIPATH_CHANGE_CAUSE_SUSPEND_ENTER = 100, NB_MULTIPATH_CHANGE_CAUSE_SUSPEND_LEAVE = 101, NB_MULTIPATH_CHANGE_CAUSE_CONN_PROPERTIES_UPDATE = 102 } | Defines the enumeration of the reasons why multi-network concurrency status changes. |
| [NetworkBoost_MultiPathState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_multipathstate){ NB_MULTIPATH_IDLE = 0, NB_MULTIPATH_CREATING = 1, NB_MULTIPATH_CREATED = 2, NB_MULTIPATH_RELEASING = 3 } | Defines the enumeration for the status of multi-network concurrency. |
| [NetworkBoost_MultiPathAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_multipathaction){ NB_MULTIPATH_ACTION_REQUEST = 0, NB_MULTIPATH_ACTION_RELEASE = 1 } | Defines the enumeration of suggested multi-network concurrency actions. |

#### Functions

| Name | Description |
| --- | --- |
| int32_t [HMS_NetworkBoost_RegisterHandoverChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_registerhandoverchangecallback) ([HMS_NetworkBoost_HandoverCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_callback) *callback, uint32_t *callbackId) | Registers the network handover callback. |
| int32_t [HMS_NetworkBoost_UnregisterHandoverChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_unregisterhandoverchangecallback) (uint32_t callbackId) | Unregisters the network handover callback. |
| int32_t [HMS_NetworkBoost_SetHandoverMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_sethandovermode) ([NetworkBoost_HandoverMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_handovermode-1) mode) | Defines the network handover mode. Your app can call the relevant API to change the network handover mode between delegation mode and proactive mode. The default mode is delegation. If the setting fails, the API will throw an exception. |
| int32_t [HMS_NetworkBoost_GetMultiPathQuotaStats](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_getmultipathquotastats)([NetworkBoost_MultiPathQuota](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_quota) *quota) | Obtains the quota information of multi-network concurrency, including the used and remaining quotas. |
| int32_t [HMS_NetworkBoost_RequestMultiPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_requestmultipath)([HMS_NetworkBoost_OnMultiPathRequestResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onmultipathrequestresult) result) | Initiates a multi-network concurrency request. |
| int32_t [HMS_NetworkBoost_ReleaseMultiPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_releasemultipath)() | Releases multi-network concurrency. |
| int32_t [HMS_NetworkBoost_RegisterMultiPathStateChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_registermultipathstatechangecallback)([HMS_NetworkBoost_OnMultiPathStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onmultipathstatechange) callback, uint32_t *callbackId) | Registers the callback triggered when a multi-network concurrency status change event occurs. |
| int32_t [HMS_NetworkBoost_UnregisterMultiPathStateChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_unregistermultipathstatechangecallback)(uint32_t callbackId) | Unregisters the callback triggered when a multi-network concurrency status change event occurs. |
| int32_t [HMS_NetworkBoost_RegisterMultiPathRecommendationCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_registermultipathrecommendationcallback)([HMS_NetworkBoost_OnMultiPathRecommendation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onmultipathrecommendation) callback, uint32_t *callbackId) | Registers the callback triggered when the multi-network concurrency suggestion provided by the device changes. |
| int32_t [HMS_NetworkBoost_UnregisterMultiPathRecommendationCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_unregistermultipathrecommendationcallback)(uint32_t callbackId) | Unregisters the callback triggered when the multi-network concurrency suggestion provided by the device changes. |
