---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6101
fileName: js-apidiff-arkweb-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:11"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: global; API declaration: declare class WebCookie Difference: NA | Class Name: global; API declaration: declare class WebCookie Difference: 23 | component/web.d.ts |
| Function changed | Class Name: WebAttribute; API declaration: enableNativeEmbedMode(mode: boolean): WebAttribute; Difference: mode: boolean | Class Name: WebAttribute; API declaration: enableNativeEmbedMode(enabled: boolean): WebAttribute; Difference: enabled: boolean | component/web.d.ts |
| Function changed | Class Name: WebviewController; API declaration: registerJavaScriptProxy(object: object, name: string, methodList: Array<string>, asyncMethodList?: Array<string>, permission?: string): void; Difference: object: object, name: string, methodList: Array<string>, asyncMethodList?: Array<string>, permission?: string | Class Name: WebviewController; API declaration: registerJavaScriptProxy(jsObject: object, name: string, methodList: Array<string>, asyncMethodList?: Array<string>, permission?: string): void; Difference: jsObject: object, name: string, methodList: Array<string>, asyncMethodList?: Array<string>, permission?: string | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: global; API declaration: type OnCameraCaptureStateChangeCallback = (event: CameraCaptureStateChangeInfo) => void; Difference: type OnCameraCaptureStateChangeCallback = (event: CameraCaptureStateChangeInfo) => void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: type OnMicrophoneCaptureStateChangeCallback = (event: MicrophoneCaptureStateChangeInfo) => void; Difference: type OnMicrophoneCaptureStateChangeCallback = (event: MicrophoneCaptureStateChangeInfo) => void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum ConsoleMessageSource Difference: declare enum ConsoleMessageSource | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: XML = 0 Difference: XML = 0 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: JAVASCRIPT = 1 Difference: JAVASCRIPT = 1 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: NETWORK = 2 Difference: NETWORK = 2 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: CONSOLE_API = 3 Difference: CONSOLE_API = 3 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: STORAGE = 4 Difference: STORAGE = 4 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: RENDERING = 5 Difference: RENDERING = 5 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: SECURITY = 6 Difference: SECURITY = 6 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: OTHER = 7 Difference: OTHER = 7 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: DEPRECATION = 8 Difference: DEPRECATION = 8 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: WORKER = 9 Difference: WORKER = 9 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: VIOLATION = 10 Difference: VIOLATION = 10 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: INTERVENTION = 11 Difference: INTERVENTION = 11 | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessageSource; API declaration: RECOMMENDATION = 12 Difference: RECOMMENDATION = 12 | component/web.d.ts |
| API added | NA | Class Name: FileSelectorParam; API declaration: getSuggestedName(): string; Difference: getSuggestedName(): string; | component/web.d.ts |
| API added | NA | Class Name: FileSelectorParam; API declaration: getDefaultPath(): string; Difference: getDefaultPath(): string; | component/web.d.ts |
| API added | NA | Class Name: FileSelectorParam; API declaration: getDescriptions(): Array<string>; Difference: getDescriptions(): Array<string>; | component/web.d.ts |
| API added | NA | Class Name: FileSelectorParam; API declaration: isAcceptAllOptionExcluded(): boolean; Difference: isAcceptAllOptionExcluded(): boolean; | component/web.d.ts |
| API added | NA | Class Name: FileSelectorParam; API declaration: getAcceptableFileTypes(): Array<Array<AcceptableFileType>>; Difference: getAcceptableFileTypes(): Array<Array<AcceptableFileType>>; | component/web.d.ts |
| API added | NA | Class Name: WebContextMenuResult; API declaration: requestPasswordAutoFill(): void; Difference: requestPasswordAutoFill(): void; | component/web.d.ts |
| API added | NA | Class Name: ConsoleMessage; API declaration: getSource(): ConsoleMessageSource; Difference: getSource(): ConsoleMessageSource; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface UrlRegexRule Difference: declare interface UrlRegexRule | component/web.d.ts |
| API added | NA | Class Name: UrlRegexRule; API declaration: secondLevelDomain: string; Difference: secondLevelDomain: string; | component/web.d.ts |
| API added | NA | Class Name: UrlRegexRule; API declaration: rule: string; Difference: rule: string; | component/web.d.ts |
| API added | NA | Class Name: ScriptItem; API declaration: urlRegexRules?: Array<UrlRegexRule>; Difference: urlRegexRules?: Array<UrlRegexRule>; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum NavigationPolicy Difference: declare enum NavigationPolicy | component/web.d.ts |
| API added | NA | Class Name: NavigationPolicy; API declaration: NEW_POPUP = 0 Difference: NEW_POPUP = 0 | component/web.d.ts |
| API added | NA | Class Name: NavigationPolicy; API declaration: NEW_WINDOW = 1 Difference: NEW_WINDOW = 1 | component/web.d.ts |
| API added | NA | Class Name: NavigationPolicy; API declaration: NEW_BACKGROUND_TAB = 2 Difference: NEW_BACKGROUND_TAB = 2 | component/web.d.ts |
| API added | NA | Class Name: NavigationPolicy; API declaration: NEW_FOREGROUND_TAB = 3 Difference: NEW_FOREGROUND_TAB = 3 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface WindowFeatures Difference: declare interface WindowFeatures | component/web.d.ts |
| API added | NA | Class Name: WindowFeatures; API declaration: height: number; Difference: height: number; | component/web.d.ts |
| API added | NA | Class Name: WindowFeatures; API declaration: width: number; Difference: width: number; | component/web.d.ts |
| API added | NA | Class Name: WindowFeatures; API declaration: x: number; Difference: x: number; | component/web.d.ts |
| API added | NA | Class Name: WindowFeatures; API declaration: y: number; Difference: y: number; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface OnWindowNewExtEvent Difference: declare interface OnWindowNewExtEvent | component/web.d.ts |
| API added | NA | Class Name: OnWindowNewExtEvent; API declaration: isAlert: boolean; Difference: isAlert: boolean; | component/web.d.ts |
| API added | NA | Class Name: OnWindowNewExtEvent; API declaration: isUserTrigger: boolean; Difference: isUserTrigger: boolean; | component/web.d.ts |
| API added | NA | Class Name: OnWindowNewExtEvent; API declaration: targetUrl: string; Difference: targetUrl: string; | component/web.d.ts |
| API added | NA | Class Name: OnWindowNewExtEvent; API declaration: handler: ControllerHandler; Difference: handler: ControllerHandler; | component/web.d.ts |
| API added | NA | Class Name: OnWindowNewExtEvent; API declaration: windowFeatures: WindowFeatures; Difference: windowFeatures: WindowFeatures; | component/web.d.ts |
| API added | NA | Class Name: OnWindowNewExtEvent; API declaration: navigationPolicy: NavigationPolicy; Difference: navigationPolicy: NavigationPolicy; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: type TextSelectionChangeCallback = (selectionText: string) => void; Difference: type TextSelectionChangeCallback = (selectionText: string) => void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface FirstScreenPaint Difference: declare interface FirstScreenPaint | component/web.d.ts |
| API added | NA | Class Name: FirstScreenPaint; API declaration: url: string; Difference: url: string; | component/web.d.ts |
| API added | NA | Class Name: FirstScreenPaint; API declaration: navigationStartTime: number; Difference: navigationStartTime: number; | component/web.d.ts |
| API added | NA | Class Name: FirstScreenPaint; API declaration: firstScreenPaintTime: number; Difference: firstScreenPaintTime: number; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: type OnFirstScreenPaintCallback = (firstScreenPaint: FirstScreenPaint) => void; Difference: type OnFirstScreenPaintCallback = (firstScreenPaint: FirstScreenPaint) => void; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onWindowNewExt(callback: Callback<OnWindowNewExtEvent>): WebAttribute; Difference: onWindowNewExt(callback: Callback<OnWindowNewExtEvent>): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onFirstScreenPaint(callback: OnFirstScreenPaintCallback): WebAttribute; Difference: onFirstScreenPaint(callback: OnFirstScreenPaintCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: enableAutoFill(value: boolean): WebAttribute; Difference: enableAutoFill(value: boolean): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onTextSelectionChange(callback: TextSelectionChangeCallback): WebAttribute; Difference: onTextSelectionChange(callback: TextSelectionChangeCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: enableImageAnalyzer(enable: boolean): WebAttribute; Difference: enableImageAnalyzer(enable: boolean): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onCameraCaptureStateChange(callback: OnCameraCaptureStateChangeCallback): WebAttribute; Difference: onCameraCaptureStateChange(callback: OnCameraCaptureStateChangeCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onMicrophoneCaptureStateChange(callback: OnMicrophoneCaptureStateChangeCallback): WebAttribute; Difference: onMicrophoneCaptureStateChange(callback: OnMicrophoneCaptureStateChangeCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface AcceptableFileType Difference: declare interface AcceptableFileType | component/web.d.ts |
| API added | NA | Class Name: AcceptableFileType; API declaration: mimeType: string; Difference: mimeType: string; | component/web.d.ts |
| API added | NA | Class Name: AcceptableFileType; API declaration: acceptableType: Array<string>; Difference: acceptableType: Array<string>; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface CameraCaptureStateChangeInfo Difference: declare interface CameraCaptureStateChangeInfo | component/web.d.ts |
| API added | NA | Class Name: CameraCaptureStateChangeInfo; API declaration: originalState: CameraCaptureState; Difference: originalState: CameraCaptureState; | component/web.d.ts |
| API added | NA | Class Name: CameraCaptureStateChangeInfo; API declaration: newState: CameraCaptureState; Difference: newState: CameraCaptureState; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum CameraCaptureState Difference: declare enum CameraCaptureState | component/web.d.ts |
| API added | NA | Class Name: CameraCaptureState; API declaration: NONE = 0 Difference: NONE = 0 | component/web.d.ts |
| API added | NA | Class Name: CameraCaptureState; API declaration: PAUSED = 1 Difference: PAUSED = 1 | component/web.d.ts |
| API added | NA | Class Name: CameraCaptureState; API declaration: ACTIVE = 2 Difference: ACTIVE = 2 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface MicrophoneCaptureStateChangeInfo Difference: declare interface MicrophoneCaptureStateChangeInfo | component/web.d.ts |
| API added | NA | Class Name: MicrophoneCaptureStateChangeInfo; API declaration: originalState: MicrophoneCaptureState; Difference: originalState: MicrophoneCaptureState; | component/web.d.ts |
| API added | NA | Class Name: MicrophoneCaptureStateChangeInfo; API declaration: newState: MicrophoneCaptureState; Difference: newState: MicrophoneCaptureState; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum MicrophoneCaptureState Difference: declare enum MicrophoneCaptureState | component/web.d.ts |
| API added | NA | Class Name: MicrophoneCaptureState; API declaration: NONE = 0 Difference: NONE = 0 | component/web.d.ts |
| API added | NA | Class Name: MicrophoneCaptureState; API declaration: PAUSED = 1 Difference: PAUSED = 1 | component/web.d.ts |
| API added | NA | Class Name: MicrophoneCaptureState; API declaration: ACTIVE = 2 Difference: ACTIVE = 2 | component/web.d.ts |
| API added | NA | Class Name: ArkWebEngineVersion; API declaration: ARKWEB_EVERGREEN = 99999 Difference: ARKWEB_EVERGREEN = 99999 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebCookieManager; API declaration: static fetchAllCookies(incognito: boolean): Promise<Array<WebHttpCookie>>; Difference: static fetchAllCookies(incognito: boolean): Promise<Array<WebHttpCookie>>; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: ERR_DURATION_OUT_OF_RANGE = -6 Difference: ERR_DURATION_OUT_OF_RANGE = -6 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebBlanklessErrorCode; API declaration: ERR_EXPIRATION_TIME_OUT_OF_RANGE = -7 Difference: ERR_EXPIRATION_TIME_OUT_OF_RANGE = -7 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: enum BlanklessFrameInterpolationState Difference: enum BlanklessFrameInterpolationState | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessFrameInterpolationState; API declaration: FRAME_INTERPOLATION_SUCCEEDED = 0 Difference: FRAME_INTERPOLATION_SUCCEEDED = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessFrameInterpolationState; API declaration: FRAME_INTERPOLATION_FAILED = 1 Difference: FRAME_INTERPOLATION_FAILED = 1 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessFrameInterpolationState; API declaration: FRAME_INTERPOLATION_REMOVED = 2 Difference: FRAME_INTERPOLATION_REMOVED = 2 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: interface BlanklessFrameInterpolationInfo Difference: interface BlanklessFrameInterpolationInfo | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessFrameInterpolationInfo; API declaration: key: string; Difference: key: string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessFrameInterpolationInfo; API declaration: state: BlanklessFrameInterpolationState; Difference: state: BlanklessFrameInterpolationState; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessFrameInterpolationInfo; API declaration: timestamp: number; Difference: timestamp: number; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessFrameInterpolationInfo; API declaration: reason: string; Difference: reason: string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: interface BlanklessLoadingParam Difference: interface BlanklessLoadingParam | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessLoadingParam; API declaration: enable: boolean; Difference: enable: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessLoadingParam; API declaration: duration?: number; Difference: duration?: number; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessLoadingParam; API declaration: expirationTime?: number; Difference: expirationTime?: number; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: BlanklessLoadingParam; API declaration: callback?: Callback<BlanklessFrameInterpolationInfo>; Difference: callback?: Callback<BlanklessFrameInterpolationInfo>; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: static isActiveWebEngineEvergreen(): boolean; Difference: static isActiveWebEngineEvergreen(): boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: setBlanklessLoadingWithParams(key: string, param: BlanklessLoadingParam): WebBlanklessErrorCode; Difference: setBlanklessLoadingWithParams(key: string, param: BlanklessLoadingParam): WebBlanklessErrorCode; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: static setScrollbarMode(scrollbarMode: ScrollbarMode): void; Difference: static setScrollbarMode(scrollbarMode: ScrollbarMode): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: resumeMicrophone(): void; Difference: resumeMicrophone(): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: pauseMicrophone(): void; Difference: pauseMicrophone(): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: stopMicrophone(): void; Difference: stopMicrophone(): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: enum ScrollbarMode Difference: enum ScrollbarMode | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: ScrollbarMode; API declaration: OVERLAY_LAYOUT_SCROLLBAR = 0 Difference: OVERLAY_LAYOUT_SCROLLBAR = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: ScrollbarMode; API declaration: FORCE_DISPLAY_SCROLLBAR = 1 Difference: FORCE_DISPLAY_SCROLLBAR = 1 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: enum WebHttpCookieSameSitePolicy Difference: enum WebHttpCookieSameSitePolicy | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookieSameSitePolicy; API declaration: NONE = 0 Difference: NONE = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookieSameSitePolicy; API declaration: LAX = 1 Difference: LAX = 1 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookieSameSitePolicy; API declaration: STRICT = 2 Difference: STRICT = 2 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: interface WebHttpCookie Difference: interface WebHttpCookie | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: samesitePolicy: WebHttpCookieSameSitePolicy; Difference: samesitePolicy: WebHttpCookieSameSitePolicy; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: expiresDate: string; Difference: expiresDate: string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: name: string; Difference: name: string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: isSessionCookie: boolean; Difference: isSessionCookie: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: value: string; Difference: value: string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: path: string; Difference: path: string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: isHttpOnly: boolean; Difference: isHttpOnly: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: isSecure: boolean; Difference: isSecure: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebHttpCookie; API declaration: domain: string; Difference: domain: string; | api/@ohos.web.webview.d.ts |
| Addedkit | Class Name: global; API declaration: component\web.d.ts Difference: NA | Class Name: global; API declaration: component\web.d.ts Difference: ArkWeb | component/web.d.ts |
