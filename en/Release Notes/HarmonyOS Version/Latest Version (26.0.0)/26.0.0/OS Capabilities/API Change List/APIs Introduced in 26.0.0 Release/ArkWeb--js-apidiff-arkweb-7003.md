---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-7003
fileName: js-apidiff-arkweb-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:04"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：WebviewController； API declaration：getSubframeErrorPageEnabled(): boolean; Difference：getSubframeErrorPageEnabled(): boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：enableMediaNetworkProxy(enabled: boolean): WebAttribute; Difference：enableMediaNetworkProxy(enabled: boolean): WebAttribute; | component/web.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name：WebCookieManager； API declaration：static fetchCookieSync(url: string, incognito?: boolean): string; Difference：static fetchCookieSync(url: string, incognito?: boolean): string; | Class Name：WebCookieManager； API declaration：static fetchCookieSync(url: string, incognito?: boolean, includePartitionedCookies?: boolean): string; Difference：static fetchCookieSync(url: string, incognito?: boolean, includePartitionedCookies?: boolean): string; | api/@ohos.web.webview.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name：WebviewController； API declaration：setErrorPageEnabled(enable: boolean): void; Difference：setErrorPageEnabled(enable: boolean): void; | Class Name：WebviewController； API declaration：setErrorPageEnabled(enable: boolean, includeSubframe: boolean): void; Difference：setErrorPageEnabled(enable: boolean, includeSubframe: boolean): void; | api/@ohos.web.webview.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：WebCookieManager； API declaration：static fetchCookie(url: string, callback: AsyncCallback<string>): void; Difference：static fetchCookie(url: string, callback: AsyncCallback<string>): void; | Class Name：WebCookieManager； API declaration：static fetchCookie(url: string, incognito: boolean, includePartitionedCookies: boolean): Promise<string>; Difference：static fetchCookie(url: string, incognito: boolean, includePartitionedCookies: boolean): Promise<string>; | api/@ohos.web.webview.d.ts |
