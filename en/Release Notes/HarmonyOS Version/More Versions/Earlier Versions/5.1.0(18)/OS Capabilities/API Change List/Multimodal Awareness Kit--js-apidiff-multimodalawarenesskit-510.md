---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-510
fileName: js-apidiff-multimodalawarenesskit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Multimodal Awareness Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace deviceStatus Difference: declare namespace deviceStatus | api/@ohos.multimodalAwareness.deviceStatus.d.ts |
| API added | NA | Class Name: deviceStatus; API declaration: export enum SteadyStandingStatus Difference: export enum SteadyStandingStatus | api/@ohos.multimodalAwareness.deviceStatus.d.ts |
| API added | NA | Class Name: SteadyStandingStatus; API declaration: STATUS_EXIT = 0 Difference: STATUS_EXIT = 0 | api/@ohos.multimodalAwareness.deviceStatus.d.ts |
| API added | NA | Class Name: SteadyStandingStatus; API declaration: STATUS_ENTER = 1 Difference: STATUS_ENTER = 1 | api/@ohos.multimodalAwareness.deviceStatus.d.ts |
| API added | NA | Class Name: deviceStatus; API declaration: function on(type: 'steadyStandingDetect', callback: Callback<SteadyStandingStatus>): void; Difference: function on(type: 'steadyStandingDetect', callback: Callback<SteadyStandingStatus>): void; | api/@ohos.multimodalAwareness.deviceStatus.d.ts |
| API added | NA | Class Name: deviceStatus; API declaration: function off(type: 'steadyStandingDetect', callback?: Callback<SteadyStandingStatus>): void; Difference: function off(type: 'steadyStandingDetect', callback?: Callback<SteadyStandingStatus>): void; | api/@ohos.multimodalAwareness.deviceStatus.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace metadataBinding Difference: declare namespace metadataBinding | api/@ohos.multimodalAwareness.metadataBinding.d.ts |
| API added | NA | Class Name: metadataBinding; API declaration: function submitMetadata(metadata: string): void; Difference: function submitMetadata(metadata: string): void; | api/@ohos.multimodalAwareness.metadataBinding.d.ts |
| API added | NA | Class Name: metadataBinding; API declaration: function on(type: 'operationSubmitMetadata', bundleName: string, callback: Callback<number>): void; Difference: function on(type: 'operationSubmitMetadata', bundleName: string, callback: Callback<number>): void; | api/@ohos.multimodalAwareness.metadataBinding.d.ts |
| API added | NA | Class Name: metadataBinding; API declaration: function off(type: 'operationSubmitMetadata', bundleName: string, callback?: Callback<number>): void; Difference: function off(type: 'operationSubmitMetadata', bundleName: string, callback?: Callback<number>): void; | api/@ohos.multimodalAwareness.metadataBinding.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.multimodalAwareness.deviceStatus.d.ts Difference: MultimodalAwarenessKit | api/@ohos.multimodalAwareness.deviceStatus.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.multimodalAwareness.metadataBinding.d.ts Difference: MultimodalAwarenessKit | api/@ohos.multimodalAwareness.metadataBinding.d.ts |
