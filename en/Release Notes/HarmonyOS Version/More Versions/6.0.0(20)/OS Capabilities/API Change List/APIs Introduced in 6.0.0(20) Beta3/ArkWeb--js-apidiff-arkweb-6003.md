---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6003
fileName: js-apidiff-arkweb-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:11"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: webview; API declaration: enum WebDestroyMode Difference: enum WebDestroyMode | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebDestroyMode; API declaration: NORMAL_MODE = 0 Difference: NORMAL_MODE = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebDestroyMode; API declaration: FAST_MODE = 1 Difference: FAST_MODE = 1 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: global; API declaration: type OnOverrideErrorPageCallback = (errorPageEvent: OnErrorReceiveEvent) => string; Difference: type OnOverrideErrorPageCallback = (errorPageEvent: OnErrorReceiveEvent) => string; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface OnPdfScrollEvent Difference: declare interface OnPdfScrollEvent | component/web.d.ts |
| API added | NA | Class Name: OnPdfScrollEvent; API declaration: url: string; Difference: url: string; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface OnPdfLoadEvent Difference: declare interface OnPdfLoadEvent | component/web.d.ts |
| API added | NA | Class Name: OnPdfLoadEvent; API declaration: result: PdfLoadResult; Difference: result: PdfLoadResult; | component/web.d.ts |
| API added | NA | Class Name: OnPdfLoadEvent; API declaration: url: string; Difference: url: string; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum WebBypassVsyncCondition Difference: declare enum WebBypassVsyncCondition | component/web.d.ts |
| API added | NA | Class Name: WebBypassVsyncCondition; API declaration: NONE = 0 Difference: NONE = 0 | component/web.d.ts |
| API added | NA | Class Name: WebBypassVsyncCondition; API declaration: SCROLLBY_FROM_ZERO_OFFSET = 1 Difference: SCROLLBY_FROM_ZERO_OFFSET = 1 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum PdfLoadResult Difference: declare enum PdfLoadResult | component/web.d.ts |
| API added | NA | Class Name: PdfLoadResult; API declaration: LOAD_SUCCESS = 0 Difference: LOAD_SUCCESS = 0 | component/web.d.ts |
| API added | NA | Class Name: PdfLoadResult; API declaration: PARSE_ERROR_FILE = 1 Difference: PARSE_ERROR_FILE = 1 | component/web.d.ts |
| API added | NA | Class Name: PdfLoadResult; API declaration: PARSE_ERROR_FORMAT = 2 Difference: PARSE_ERROR_FORMAT = 2 | component/web.d.ts |
| API added | NA | Class Name: PdfLoadResult; API declaration: PARSE_ERROR_PASSWORD = 3 Difference: PARSE_ERROR_PASSWORD = 3 | component/web.d.ts |
| API added | NA | Class Name: PdfLoadResult; API declaration: PARSE_ERROR_HANDLER = 4 Difference: PARSE_ERROR_HANDLER = 4 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum GestureFocusMode Difference: declare enum GestureFocusMode | component/web.d.ts |
| API added | NA | Class Name: GestureFocusMode; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | component/web.d.ts |
| API added | NA | Class Name: GestureFocusMode; API declaration: GESTURE_TAP_AND_LONG_PRESS = 1 Difference: GESTURE_TAP_AND_LONG_PRESS = 1 | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: getPageOffset(): ScrollOffset; Difference: getPageOffset(): ScrollOffset; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: avoidVisibleViewportBottom(avoidHeight: number): void; Difference: avoidVisibleViewportBottom(avoidHeight: number): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static enablePrivateNetworkAccess(enable: boolean): void; Difference: static enablePrivateNetworkAccess(enable: boolean): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static isPrivateNetworkAccessEnabled(): boolean; Difference: static isPrivateNetworkAccessEnabled(): boolean; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: getErrorPageEnabled(): boolean; Difference: getErrorPageEnabled(): boolean; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: setErrorPageEnabled(enable: boolean): void; Difference: setErrorPageEnabled(enable: boolean): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static setWebDestroyMode(mode: WebDestroyMode): void; Difference: static setWebDestroyMode(mode: WebDestroyMode): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: onOverrideErrorPage(callback: OnOverrideErrorPageCallback): WebAttribute; Difference: onOverrideErrorPage(callback: OnOverrideErrorPageCallback): WebAttribute; | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: onPdfScrollAtBottom(callback: Callback<OnPdfScrollEvent>): WebAttribute; Difference: onPdfScrollAtBottom(callback: Callback<OnPdfScrollEvent>): WebAttribute; | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: onPdfLoadEvent(callback: Callback<OnPdfLoadEvent>): WebAttribute; Difference: onPdfLoadEvent(callback: Callback<OnPdfLoadEvent>): WebAttribute; | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: bypassVsyncCondition(condition: WebBypassVsyncCondition): WebAttribute; Difference: bypassVsyncCondition(condition: WebBypassVsyncCondition): WebAttribute; | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: gestureFocusMode(mode: GestureFocusMode): WebAttribute; Difference: gestureFocusMode(mode: GestureFocusMode): WebAttribute; | component/web.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: WebResourceHandler; API declaration: didFail(code: WebNetErrorList): void; Difference: didFail(code: WebNetErrorList): void; | Class Name: WebResourceHandler; API declaration: didFail(code: WebNetErrorList, completeIfNoResponse: boolean): void; Difference: didFail(code: WebNetErrorList, completeIfNoResponse: boolean): void; | api/@ohos.web.webview.d.ts |
