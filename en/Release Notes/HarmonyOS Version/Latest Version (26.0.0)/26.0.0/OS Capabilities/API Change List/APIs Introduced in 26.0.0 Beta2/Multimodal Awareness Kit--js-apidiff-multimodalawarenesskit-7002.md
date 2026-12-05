---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-7002
fileName: js-apidiff-multimodalawarenesskit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Multimodal Awareness Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name：motion； API declaration：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; Difference：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | Class Name：motion； API declaration：function on(type: 'operatingHandChanged', callback: Callback<OperatingHandStatus>): void; Difference：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE [since 20] | api/@ohos.multimodalAwareness.motion.d.ts |
| Permission changed | Class Name：motion； API declaration：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; Difference：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | Class Name：motion； API declaration：function off(type: 'operatingHandChanged', callback?: Callback<OperatingHandStatus>): void; Difference：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE [since 20] | api/@ohos.multimodalAwareness.motion.d.ts |
| Permission changed | Class Name：motion； API declaration：function getRecentOperatingHandStatus(): OperatingHandStatus; Difference：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE | Class Name：motion； API declaration：function getRecentOperatingHandStatus(): OperatingHandStatus; Difference：ohos.permission.ACTIVITY_MOTION or ohos.permission.DETECT_GESTURE [since 20] | api/@ohos.multimodalAwareness.motion.d.ts |
