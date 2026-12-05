---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-7002
fileName: js-apidiff-multimodalawarenesskit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:21"
---
# Multimodal Awareness Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 权限变更 | 类名：motion； API声明：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; 差异内容：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | 类名：motion； API声明：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; 差异内容：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE [since 20] | api/@ohos.multimodalAwareness.motion.d.ts |
| 权限变更 | 类名：motion； API声明：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; 差异内容：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | 类名：motion； API声明：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; 差异内容：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE [since 20] | api/@ohos.multimodalAwareness.motion.d.ts |
| 权限变更 | 类名：motion； API声明：function getRecentOperatingHandStatus(): OperatingHandStatus; 差异内容：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | 类名：motion； API声明：function getRecentOperatingHandStatus(): OperatingHandStatus; 差异内容：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE [since 20] | api/@ohos.multimodalAwareness.motion.d.ts |
