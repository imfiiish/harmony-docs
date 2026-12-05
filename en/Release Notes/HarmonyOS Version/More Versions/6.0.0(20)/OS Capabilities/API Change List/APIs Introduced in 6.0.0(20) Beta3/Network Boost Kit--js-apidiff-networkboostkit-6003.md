---
title: "Network Boost Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkboostkit-6003
fileName: js-apidiff-networkboostkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Network Boost Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Custom type changed | Class Name: netQuality; API declaration: type ServiceType = 'default' \| 'background' \| 'realtimeVoice' \| 'realtimeVideo' \| 'callSignaling' \| 'realtimeGame' \| 'normalGame' \| 'shortVideo' \| 'longVideo' \| 'livestreamingAnchor' \| 'livestreamingWatcher' \| 'download' \| 'upload' \| 'browser'; Difference: 'default' \| 'background' \| 'realtimeVoice' \| 'realtimeVideo' \| 'callSignaling' \| 'realtimeGame' \| 'normalGame' \| 'shortVideo' \| 'longVideo' \| 'livestreamingAnchor' \| 'livestreamingWatcher' \| 'download' \| 'upload' \| 'browser' | Class Name: netQuality; API declaration: type ServiceType = 'default' \| 'background' \| 'realtimeVoice' \| 'realtimeVideo' \| 'callSignaling' \| 'realtimeGame' \| 'normalGame' \| 'shortVideo' \| 'longVideo' \| 'livestreamingAnchor' \| 'livestreamingWatcher' \| 'download' \| 'upload' \| 'browser' \| 'transaction' \| 'shopping' \| 'detection' \| 'cloudService' \| 'voiceConference' \| 'videoConference' \| 'audio' \| 'navigation' \| 'seckillService' \| 'login'; Difference: 'default' \| 'background' \| 'realtimeVoice' \| 'realtimeVideo' \| 'callSignaling' \| 'realtimeGame' \| 'normalGame' \| 'shortVideo' \| 'longVideo' \| 'livestreamingAnchor' \| 'livestreamingWatcher' \| 'download' \| 'upload' \| 'browser' \| 'transaction' \| 'shopping' \| 'detection' \| 'cloudService' \| 'voiceConference' \| 'videoConference' \| 'audio' \| 'navigation' \| 'seckillService' \| 'login' | api/@hms.networkboost.netquality.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace netBoost Difference: declare namespace netBoost | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: netBoost; API declaration: function setSceneDesc(sceneDesc: SceneDesc): void; Difference: function setSceneDesc(sceneDesc: SceneDesc): void; | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: netBoost; API declaration: interface SceneDesc Difference: interface SceneDesc | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: SceneDesc; API declaration: scene: netQuality.ServiceType; Difference: scene: netQuality.ServiceType; | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: SceneDesc; API declaration: sceneEvent: SceneEvent; Difference: sceneEvent: SceneEvent; | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: SceneDesc; API declaration: startTime?: number; Difference: startTime?: number; | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: SceneDesc; API declaration: duration?: number; Difference: duration?: number; | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: netBoost; API declaration: enum SceneEvent Difference: enum SceneEvent | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: SceneEvent; API declaration: SCENE_EVENT_ENTER = 0 Difference: SCENE_EVENT_ENTER = 0 | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: SceneEvent; API declaration: SCENE_EVENT_UPDATE = 1 Difference: SCENE_EVENT_UPDATE = 1 | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: SceneEvent; API declaration: SCENE_EVENT_LEAVE = 2 Difference: SCENE_EVENT_LEAVE = 2 | api/@hms.networkboost.netBoost.d.ts |
| API added | NA | Class Name: netHandover; API declaration: function getMultiPathQuotaStats(): MultiPathQuota; Difference: function getMultiPathQuotaStats(): MultiPathQuota; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: function requestMultiPath(callback: Callback<MultiPathRequestResult>): void; Difference: function requestMultiPath(callback: Callback<MultiPathRequestResult>): void; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: function releaseMultiPath(): void; Difference: function releaseMultiPath(): void; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: function on(type: 'multiPathStateChange', callback: Callback<MultiPathStateInfo>): void; Difference: function on(type: 'multiPathStateChange', callback: Callback<MultiPathStateInfo>): void; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: function off(type: 'multiPathStateChange', callback?: Callback<MultiPathStateInfo>): void; Difference: function off(type: 'multiPathStateChange', callback?: Callback<MultiPathStateInfo>): void; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: function on(type: 'multiPathRecommendation', callback: Callback<MultiPathRecommendationInfo>): void; Difference: function on(type: 'multiPathRecommendation', callback: Callback<MultiPathRecommendationInfo>): void; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: function off(type: 'multiPathRecommendation', callback?: Callback<MultiPathRecommendationInfo>): void; Difference: function off(type: 'multiPathRecommendation', callback?: Callback<MultiPathRecommendationInfo>): void; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: interface MultiPathQuotaInfo Difference: interface MultiPathQuotaInfo | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathQuotaInfo; API declaration: count: number; Difference: count: number; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathQuotaInfo; API declaration: duration: number; Difference: duration: number; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: interface MultiPathQuota Difference: interface MultiPathQuota | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathQuota; API declaration: readonly used: MultiPathQuotaInfo; Difference: readonly used: MultiPathQuotaInfo; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathQuota; API declaration: readonly remaining: MultiPathQuotaInfo; Difference: readonly remaining: MultiPathQuotaInfo; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: interface MultiPathRecommendationInfo Difference: interface MultiPathRecommendationInfo | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathRecommendationInfo; API declaration: action: MultiPathAction; Difference: action: MultiPathAction; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: interface MultiPathRequestResult Difference: interface MultiPathRequestResult | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathRequestResult; API declaration: result: MultiPathErrorResult; Difference: result: MultiPathErrorResult; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: interface MultiPathStateInfo Difference: interface MultiPathStateInfo | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathStateInfo; API declaration: multiPathState: MultiPathState; Difference: multiPathState: MultiPathState; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathStateInfo; API declaration: cause: MultiPathChangeCause; Difference: cause: MultiPathChangeCause; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathStateInfo; API declaration: netHandle: connection.NetHandle; Difference: netHandle: connection.NetHandle; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathStateInfo; API declaration: pathState: PathState; Difference: pathState: PathState; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathStateInfo; API declaration: pathType: netQuality.PathType; Difference: pathType: netQuality.PathType; | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: enum PathState Difference: enum PathState | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: PathState; API declaration: PATH_IDLE = 0 Difference: PATH_IDLE = 0 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: PathState; API declaration: PATH_CONNECTED = 1 Difference: PATH_CONNECTED = 1 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: PathState; API declaration: PATH_SUSPENDED = 2 Difference: PATH_SUSPENDED = 2 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: enum MultiPathState Difference: enum MultiPathState | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathState; API declaration: MULTIPATH_IDLE = 0 Difference: MULTIPATH_IDLE = 0 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathState; API declaration: MULTIPATH_CREATING = 1 Difference: MULTIPATH_CREATING = 1 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathState; API declaration: MULTIPATH_CREATED = 2 Difference: MULTIPATH_CREATED = 2 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathState; API declaration: MULTIPATH_RELEASING = 3 Difference: MULTIPATH_RELEASING = 3 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: enum MultiPathErrorResult Difference: enum MultiPathErrorResult | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathErrorResult; API declaration: MULTIPATH_ERROR_NONE = 0 Difference: MULTIPATH_ERROR_NONE = 0 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathErrorResult; API declaration: MULTIPATH_ERROR_NETWORK_REFUSED = 1 Difference: MULTIPATH_ERROR_NETWORK_REFUSED = 1 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathErrorResult; API declaration: MULTIPATH_ERROR_TIMEOUT = 2 Difference: MULTIPATH_ERROR_TIMEOUT = 2 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathErrorResult; API declaration: MULTIPATH_ERROR_LOCAL = 3 Difference: MULTIPATH_ERROR_LOCAL = 3 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: enum MultiPathChangeCause Difference: enum MultiPathChangeCause | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_REQUEST_NORMAL = 0 Difference: MULTIPATH_CHANGE_CAUSE_REQUEST_NORMAL = 0 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_NORMAL = 50 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_NORMAL = 50 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_NETWORK = 51 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_NETWORK = 51 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_USER_REFUSED = 52 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_USER_REFUSED = 52 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_NO_QUOTA = 53 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_NO_QUOTA = 53 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_POWER_CONSUMPTION = 54 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_POWER_CONSUMPTION = 54 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_INSUFFICIENT_TRAFFIC = 55 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_INSUFFICIENT_TRAFFIC = 55 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_CONFLICT = 56 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_CONFLICT = 56 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_SYS_FUSING = 57 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_SYS_FUSING = 57 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_RELEASE_SYS_DEFAULT = 99 Difference: MULTIPATH_CHANGE_CAUSE_RELEASE_SYS_DEFAULT = 99 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_SUSPEND_ENTER = 100 Difference: MULTIPATH_CHANGE_CAUSE_SUSPEND_ENTER = 100 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_SUSPEND_LEAVE = 101 Difference: MULTIPATH_CHANGE_CAUSE_SUSPEND_LEAVE = 101 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathChangeCause; API declaration: MULTIPATH_CHANGE_CAUSE_CONN_PROPERTIES_UPDATE = 102 Difference: MULTIPATH_CHANGE_CAUSE_CONN_PROPERTIES_UPDATE = 102 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: netHandover; API declaration: enum MultiPathAction Difference: enum MultiPathAction | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathAction; API declaration: MULTIPATH_ACTION_REQUEST = 0 Difference: MULTIPATH_ACTION_REQUEST = 0 | api/@hms.networkboost.handover.d.ts |
| API added | NA | Class Name: MultiPathAction; API declaration: MULTIPATH_ACTION_RELEASE = 1 Difference: MULTIPATH_ACTION_RELEASE = 1 | api/@hms.networkboost.handover.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.networkboost.netBoost.d.ts Difference: NetworkBoostKit | api/@hms.networkboost.netBoost.d.ts |
