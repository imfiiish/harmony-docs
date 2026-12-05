---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-5112
fileName: js-apidiff-multimodalawarenesskit-5112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Release"
updated: "2026-09-14 03:12:14"
---
# Multimodal Awareness Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Syscap Changed | Class Name: global; API declaration: declare namespace motion Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: global; API declaration: declare namespace motion Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| Syscap Changed | Class Name: motion; API declaration: export enum OperatingHandStatus Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: motion; API declaration: export enum OperatingHandStatus Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| Syscap Changed | Class Name: OperatingHandStatus; API declaration: UNKNOWN_STATUS = 0 Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: OperatingHandStatus; API declaration: UNKNOWN_STATUS = 0 Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| Syscap Changed | Class Name: OperatingHandStatus; API declaration: LEFT_HAND_OPERATED = 1 Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: OperatingHandStatus; API declaration: LEFT_HAND_OPERATED = 1 Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| Syscap Changed | Class Name: OperatingHandStatus; API declaration: RIGHT_HAND_OPERATED = 2 Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: OperatingHandStatus; API declaration: RIGHT_HAND_OPERATED = 2 Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| Syscap Changed | Class Name: motion; API declaration: function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: motion; API declaration: function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| Syscap Changed | Class Name: motion; API declaration: function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: motion; API declaration: function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| Syscap Changed | Class Name: motion; API declaration: function getRecentOperatingHandStatus(): OperatingHandStatus; Difference: SystemCapability.MultimodalAwarness.Motion | Class Name: motion; API declaration: function getRecentOperatingHandStatus(): OperatingHandStatus; Difference: SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
