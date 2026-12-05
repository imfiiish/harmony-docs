---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-6011
fileName: js-apidiff-basicserviceskit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:11"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: deviceInfo; API declaration: const chipType: string; Difference: const chipType: string; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: deviceInfo; API declaration: const bootCount: number; Difference: const bootCount: number; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: power; API declaration: export enum PowerKeyFilteringStrategy Difference: export enum PowerKeyFilteringStrategy | api/@ohos.power.d.ts |
| API added | NA | Class Name: PowerKeyFilteringStrategy; API declaration: DISABLE_LONG_PRESS_FILTERING = 0 Difference: DISABLE_LONG_PRESS_FILTERING = 0 | api/@ohos.power.d.ts |
| API added | NA | Class Name: PowerKeyFilteringStrategy; API declaration: LONG_PRESS_FILTERING_ONCE = 1 Difference: LONG_PRESS_FILTERING_ONCE = 1 | api/@ohos.power.d.ts |
| API added | NA | Class Name: cacheDownload; API declaration: enum SslType Difference: enum SslType | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: SslType; API declaration: TLS = 'TLS' Difference: TLS = 'TLS' | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: SslType; API declaration: TLCP = 'TLCP' Difference: TLCP = 'TLCP' | api/@ohos.request.cacheDownload.d.ts |
| API added | NA | Class Name: agent; API declaration: const VISIBILITY_COMPLETION: 1; Difference: const VISIBILITY_COMPLETION: 1; | api/@ohos.request.d.ts |
| API added | NA | Class Name: agent; API declaration: const VISIBILITY_PROGRESS: 2; Difference: const VISIBILITY_PROGRESS: 2; | api/@ohos.request.d.ts |
| API added | NA | Class Name: systemDateTime; API declaration: function getAutoTimeStatus(): boolean; Difference: function getAutoTimeStatus(): boolean; | api/@ohos.systemDateTime.d.ts |
| API added | NA | Class Name: zlib; API declaration: export enum PathSeparatorStrategy Difference: export enum PathSeparatorStrategy | api/@ohos.zlib.d.ts |
| API added | NA | Class Name: PathSeparatorStrategy; API declaration: PATH_SEPARATOR_STRATEGY_DEFAULT = 0 Difference: PATH_SEPARATOR_STRATEGY_DEFAULT = 0 | api/@ohos.zlib.d.ts |
| API added | NA | Class Name: PathSeparatorStrategy; API declaration: PATH_SEPARATOR_STRATEGY_REPLACE_BACKSLASH = 1 Difference: PATH_SEPARATOR_STRATEGY_REPLACE_BACKSLASH = 1 | api/@ohos.zlib.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CacheDownloadOptions; API declaration: sslType?: SslType; Difference: sslType?: SslType; | api/@ohos.request.cacheDownload.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CacheDownloadOptions; API declaration: caPath?: string; Difference: caPath?: string; | api/@ohos.request.cacheDownload.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Notification; API declaration: visibility?: number; Difference: visibility?: number; | api/@ohos.request.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Options; API declaration: pathSeparatorStrategy?: PathSeparatorStrategy; Difference: pathSeparatorStrategy?: PathSeparatorStrategy; | api/@ohos.zlib.d.ts |
