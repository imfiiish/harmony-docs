---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-6001
fileName: js-apidiff-multimodalawarenesskit-6001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# Multimodal Awareness Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| syscap变更 | 类名：global； API声明：declare namespace motion 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：global； API声明：declare namespace motion 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| syscap变更 | 类名：motion； API声明：export enum OperatingHandStatus 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：motion； API声明：export enum OperatingHandStatus 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| syscap变更 | 类名：OperatingHandStatus； API声明：UNKNOWN_STATUS = 0 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：OperatingHandStatus； API声明：UNKNOWN_STATUS = 0 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| syscap变更 | 类名：OperatingHandStatus； API声明：LEFT_HAND_OPERATED = 1 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：OperatingHandStatus； API声明：LEFT_HAND_OPERATED = 1 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| syscap变更 | 类名：OperatingHandStatus； API声明：RIGHT_HAND_OPERATED = 2 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：OperatingHandStatus； API声明：RIGHT_HAND_OPERATED = 2 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| syscap变更 | 类名：motion； API声明：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：motion； API声明：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| syscap变更 | 类名：motion； API声明：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：motion； API声明：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
| syscap变更 | 类名：motion； API声明：function getRecentOperatingHandStatus(): OperatingHandStatus; 差异内容：SystemCapability.MultimodalAwarness.Motion | 类名：motion； API声明：function getRecentOperatingHandStatus(): OperatingHandStatus; 差异内容：SystemCapability.MultimodalAwareness.Motion | api/@ohos.multimodalAwareness.motion.d.ts |
