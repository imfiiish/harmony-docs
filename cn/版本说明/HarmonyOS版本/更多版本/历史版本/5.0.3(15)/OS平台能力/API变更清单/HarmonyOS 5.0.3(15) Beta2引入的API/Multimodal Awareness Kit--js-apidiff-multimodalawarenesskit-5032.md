---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-5032
fileName: js-apidiff-multimodalawarenesskit-5032
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.3(15) > OS平台能力 > API变更清单 > HarmonyOS 5.0.3(15) Beta2引入的API"
updated: "2026-11-30 09:44:38"
---
# Multimodal Awareness Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明： declare namespace motion 差异内容： declare namespace motion | api/@ohos.multimodalAwareness.motion.d.ts |
| 新增API | NA | 类名：motion； API声明： export enum OperatingHandStatus 差异内容： export enum OperatingHandStatus | api/@ohos.multimodalAwareness.motion.d.ts |
| 新增API | NA | 类名：OperatingHandStatus； API声明：UNKNOWN_STATUS = 0 差异内容：UNKNOWN_STATUS = 0 | api/@ohos.multimodalAwareness.motion.d.ts |
| 新增API | NA | 类名：OperatingHandStatus； API声明：LEFT_HAND_OPERATED = 1 差异内容：LEFT_HAND_OPERATED = 1 | api/@ohos.multimodalAwareness.motion.d.ts |
| 新增API | NA | 类名：OperatingHandStatus； API声明：RIGHT_HAND_OPERATED = 2 差异内容：RIGHT_HAND_OPERATED = 2 | api/@ohos.multimodalAwareness.motion.d.ts |
| 新增API | NA | 类名：motion； API声明：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; 差异内容：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; | api/@ohos.multimodalAwareness.motion.d.ts |
| 新增API | NA | 类名：motion； API声明：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; 差异内容：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; | api/@ohos.multimodalAwareness.motion.d.ts |
| 新增API | NA | 类名：motion； API声明：function getRecentOperatingHandStatus(): OperatingHandStatus; 差异内容：function getRecentOperatingHandStatus(): OperatingHandStatus; | api/@ohos.multimodalAwareness.motion.d.ts |
| kit变更 | NA | MultimodalAwarenessKit | api/@ohos.multimodalAwareness.motion.d.ts |
