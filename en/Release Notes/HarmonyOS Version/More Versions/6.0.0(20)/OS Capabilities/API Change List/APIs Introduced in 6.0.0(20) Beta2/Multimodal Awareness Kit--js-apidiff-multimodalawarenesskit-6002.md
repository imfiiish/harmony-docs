---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-6002
fileName: js-apidiff-multimodalawarenesskit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:12"
---
# Multimodal Awareness Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name: motion; API declaration: function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; Difference: ohos.permission.ACTIVITY_MOTION | Class Name: motion; API declaration: function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; Difference: ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | api/@ohos.multimodalAwareness.motion.d.ts |
| Permission changed | Class Name: motion; API declaration: function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; Difference: ohos.permission.ACTIVITY_MOTION | Class Name: motion; API declaration: function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; Difference: ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | api/@ohos.multimodalAwareness.motion.d.ts |
| Permission changed | Class Name: motion; API declaration: function getRecentOperatingHandStatus(): OperatingHandStatus; Difference: ohos.permission.ACTIVITY_MOTION | Class Name: motion; API declaration: function getRecentOperatingHandStatus(): OperatingHandStatus; Difference: ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace userStatus Difference: declare namespace userStatus | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: userStatus; API declaration: export interface UserClassification Difference: export interface UserClassification | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: UserClassification; API declaration: ageGroup?: UserAgeGroup; Difference: ageGroup?: UserAgeGroup; | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: UserClassification; API declaration: confidence?: float; Difference: confidence?: float; | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: userStatus; API declaration: export enum UserAgeGroup Difference: export enum UserAgeGroup | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: UserAgeGroup; API declaration: OTHERS = 0 Difference: OTHERS = 0 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: UserAgeGroup; API declaration: CHILD = 1 Difference: CHILD = 1 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: userStatus; API declaration: function on(type: 'userAgeGroupDetected', callback: Callback<UserClassification>): void; Difference: function on(type: 'userAgeGroupDetected', callback: Callback<UserClassification>): void; | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: userStatus; API declaration: function off(type: 'userAgeGroupDetected', callback?: Callback<UserClassification>): void; Difference: function off(type: 'userAgeGroupDetected', callback?: Callback<UserClassification>): void; | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API added | NA | Class Name: motion; API declaration: export enum HoldingHandStatus Difference: export enum HoldingHandStatus | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: HoldingHandStatus; API declaration: NOT_HELD = 0 Difference: NOT_HELD = 0 | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: HoldingHandStatus; API declaration: LEFT_HAND_HELD = 1 Difference: LEFT_HAND_HELD = 1 | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: HoldingHandStatus; API declaration: RIGHT_HAND_HELD = 2 Difference: RIGHT_HAND_HELD = 2 | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: HoldingHandStatus; API declaration: BOTH_HANDS_HELD = 3 Difference: BOTH_HANDS_HELD = 3 | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: HoldingHandStatus; API declaration: UNKNOWN_STATUS = 16 Difference: UNKNOWN_STATUS = 16 | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: motion; API declaration: function on(type: 'holdingHandChanged', callback: Callback<HoldingHandStatus>): void; Difference: function on(type: 'holdingHandChanged', callback: Callback<HoldingHandStatus>): void; | api/@ohos.multimodalAwareness.motion.d.ts |
| API added | NA | Class Name: motion; API declaration: function off(type: 'holdingHandChanged', callback?: Callback<HoldingHandStatus>): void; Difference: function off(type: 'holdingHandChanged', callback?: Callback<HoldingHandStatus>): void; | api/@ohos.multimodalAwareness.motion.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.multimodalAwareness.userStatus.d.ts Difference: MultimodalAwarenessKit | api/@ohos.multimodalAwareness.userStatus.d.ts |
