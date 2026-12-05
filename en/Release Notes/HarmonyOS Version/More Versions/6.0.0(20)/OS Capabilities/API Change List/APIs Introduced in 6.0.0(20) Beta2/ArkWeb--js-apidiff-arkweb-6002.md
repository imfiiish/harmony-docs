---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6002
fileName: js-apidiff-arkweb-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:11"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: webview; API declaration: enum WebBlanklessErrorCode Difference: enum WebBlanklessErrorCode | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: SUCCESS = 0 Difference: SUCCESS = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: ERR_UNKNOWN = -1 Difference: ERR_UNKNOWN = -1 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: ERR_INVALID_PARAM = -2 Difference: ERR_INVALID_PARAM = -2 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: ERR_CONTROLLER_NOT_INITED = -3 Difference: ERR_CONTROLLER_NOT_INITED = -3 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: ERR_KEY_NOT_MATCH = -4 Difference: ERR_KEY_NOT_MATCH = -4 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: ERR_SIGNIFICANT_CHANGE = -5 Difference: ERR_SIGNIFICANT_CHANGE = -5 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: interface BlanklessInfo Difference: interface BlanklessInfo | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessInfo; API declaration: errCode: WebBlanklessErrorCode; Difference: errCode: WebBlanklessErrorCode; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessInfo; API declaration: similarity: number; Difference: similarity: number; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessInfo; API declaration: loadingTime: number; Difference: loadingTime: number; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: global; API declaration: type MouseInfoCallback = (event: NativeEmbedMouseInfo) => void; Difference: type MouseInfoCallback = (event: NativeEmbedMouseInfo) => void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface NativeEmbedMouseInfo Difference: declare interface NativeEmbedMouseInfo | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedMouseInfo; API declaration: embedId?: string; Difference: embedId?: string; | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedMouseInfo; API declaration: mouseEvent?: MouseEvent; Difference: mouseEvent?: MouseEvent; | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedMouseInfo; API declaration: result?: EventResult; Difference: result?: EventResult; | component/web.d.ts |
| API added | NA | Class Name: WebElementType; API declaration: LINK = 2 Difference: LINK = 2 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum AudioSessionType Difference: declare enum AudioSessionType | component/web.d.ts |
| API added | NA | Class Name: AudioSessionType; API declaration: AMBIENT = 3 Difference: AMBIENT = 3 | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: getBlanklessInfoWithKey(key: string): BlanklessInfo; Difference: getBlanklessInfoWithKey(key: string): BlanklessInfo; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: setBlanklessLoadingWithKey(key: string, is_start: boolean): WebBlanklessErrorCode; Difference: setBlanklessLoadingWithKey(key: string, is_start: boolean): WebBlanklessErrorCode; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static clearBlanklessLoadingCache(keys?: Array<string>): void; Difference: static clearBlanklessLoadingCache(keys?: Array<string>): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static setBlanklessLoadingCacheCapacity(capacity: number): number; Difference: static setBlanklessLoadingCacheCapacity(capacity: number): number; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: getProgress(): number; Difference: getProgress(): number; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: EventResult; API declaration: setMouseEventResult(result: boolean, stopPropagation?: boolean): void; Difference: setMouseEventResult(result: boolean, stopPropagation?: boolean): void; | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: onNativeEmbedMouseEvent(callback: MouseInfoCallback): WebAttribute; Difference: onNativeEmbedMouseEvent(callback: MouseInfoCallback): WebAttribute; | component/web.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: SslErrorHandler; API declaration: handleCancel(): void; Difference: handleCancel(): void; | Class Name: SslErrorHandler; API declaration: handleCancel(abortLoading: boolean): void; Difference: handleCancel(abortLoading: boolean): void; | component/web.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: WebMediaOptions; API declaration: audioSessionType?: AudioSessionType; Difference: audioSessionType?: AudioSessionType; | component/web.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OnTitleReceiveEvent; API declaration: isRealTitle?: boolean; Difference: isRealTitle?: boolean; | component/web.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SslErrorEvent; API declaration: certChainData?: Array<Uint8Array>; Difference: certChainData?: Array<Uint8Array>; | component/web.d.ts |
