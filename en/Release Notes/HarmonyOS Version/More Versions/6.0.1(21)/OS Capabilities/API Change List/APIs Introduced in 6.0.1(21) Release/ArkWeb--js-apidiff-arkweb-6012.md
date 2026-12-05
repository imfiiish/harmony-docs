---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6012
fileName: js-apidiff-arkweb-6012
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Release"
updated: "2026-09-14 03:12:09"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: ThreatType; API declaration: THREAT_NONE = 4 Difference: THREAT_NONE = 4 | component/web.d.ts |
| API added | NA | Class Name: ThreatType; API declaration: THREAT_UNPROCESSED = 5 Difference: THREAT_UNPROCESSED = 5 | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onSafeBrowsingCheckFinish(callback: OnSafeBrowsingCheckResultCallback): WebAttribute; Difference: onSafeBrowsingCheckFinish(callback: OnSafeBrowsingCheckResultCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: webview; API declaration: class PrefetchOptions Difference: class PrefetchOptions | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: PrefetchOptions; API declaration: minTimeBetweenPrefetchesMs: number; Difference: minTimeBetweenPrefetchesMs: number; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: PrefetchOptions; API declaration: ignoreCacheControlNoStore: boolean; Difference: ignoreCacheControlNoStore: boolean; | api/@ohos.web.webview.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: WebviewController; API declaration: prefetchPage(url: string, additionalHeaders?: Array<WebHeader>): void; Difference: prefetchPage(url: string, additionalHeaders?: Array<WebHeader>): void; | Class Name: WebviewController; API declaration: prefetchPage(url: string, additionalHeaders?: Array<WebHeader>, prefetchOptions?: PrefetchOptions): void; Difference: prefetchPage(url: string, additionalHeaders?: Array<WebHeader>, prefetchOptions?: PrefetchOptions): void; | api/@ohos.web.webview.d.ts |
