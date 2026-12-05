---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-7001
fileName: js-apidiff-arkweb-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：WebviewController； API declaration：static prefetchResource(request: RequestInfo, additionalHeaders?: Array<WebHeader>, cacheKey?: string, cacheValidTime?: number): void; Difference：NA | Class Name：WebviewController； API declaration：static prefetchResource(request: RequestInfo, additionalHeaders?: Array<WebHeader>, cacheKey?: string, cacheValidTime?: number): void; Difference：401 | api/@ohos.web.webview.d.ts |
| Error code added | Class Name：WebviewController； API declaration：injectOfflineResources(resourceMaps: Array<OfflineResourceMap>): void; Difference：NA | Class Name：WebviewController； API declaration：injectOfflineResources(resourceMaps: Array<OfflineResourceMap>): void; Difference：401 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：ArkWebEngineVersion； API declaration：M144 = 3 Difference：M144 = 3 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：webview； API declaration：interface SecurityParams Difference：interface SecurityParams | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：SecurityParams； API declaration：disableJITCompilation?: boolean; Difference：disableJITCompilation?: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：SecurityParams； API declaration：disableWebAssembly?: boolean; Difference：disableWebAssembly?: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：SecurityParams； API declaration：disableWebGL?: boolean; Difference：disableWebGL?: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：SecurityParams； API declaration：disablePDFViewer?: boolean; Difference：disablePDFViewer?: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：SecurityParams； API declaration：disableMathML?: boolean; Difference：disableMathML?: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：SecurityParams； API declaration：disableServiceWorker?: boolean; Difference：disableServiceWorker?: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：SecurityParams； API declaration：disableNonProxyUDP?: boolean; Difference：disableNonProxyUDP?: boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：WebviewController； API declaration：static enableAdvancedSecurityMode(securityParams: SecurityParams): void; Difference：static enableAdvancedSecurityMode(securityParams: SecurityParams): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：WebNativeMessagingExtensionContext； API declaration：startAbilityForResult(want: Want, options?: StartOptions): Promise<AbilityResult>; Difference：startAbilityForResult(want: Want, options?: StartOptions): Promise<AbilityResult>; | api/@ohos.web.WebNativeMessagingExtensionContext.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum WebKeyboardAppearanceMode Difference：declare enum WebKeyboardAppearanceMode | component/web.d.ts |
| API added | NA | Class Name：WebKeyboardAppearanceMode； API declaration：NONE_IMMERSIVE = 0 Difference：NONE_IMMERSIVE = 0 | component/web.d.ts |
| API added | NA | Class Name：WebKeyboardAppearanceMode； API declaration：IMMERSIVE = 1 Difference：IMMERSIVE = 1 | component/web.d.ts |
| API added | NA | Class Name：WebKeyboardAppearanceMode； API declaration：LIGHT_IMMERSIVE = 2 Difference：LIGHT_IMMERSIVE = 2 | component/web.d.ts |
| API added | NA | Class Name：WebKeyboardAppearanceMode； API declaration：DARK_IMMERSIVE = 3 Difference：DARK_IMMERSIVE = 3 | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：type OnInputmethodAttachedCallback = () => void; Difference：type OnInputmethodAttachedCallback = () => void; | component/web.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：scrollbarLayoutPolicy(policy: ScrollbarLayoutPolicy): WebAttribute; Difference：scrollbarLayoutPolicy(policy: ScrollbarLayoutPolicy): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：enableDrag(value: boolean): WebAttribute; Difference：enableDrag(value: boolean): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：enableScrollDirectionalLock(value: boolean, type: ScrollDirectionalLockType): WebAttribute; Difference：enableScrollDirectionalLock(value: boolean, type: ScrollDirectionalLockType): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：aiSessionOptions(aiSessions: Array<AISessionEvent>): WebAttribute; Difference：aiSessionOptions(aiSessions: Array<AISessionEvent>): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：onInputmethodAttached(callback: OnInputmethodAttachedCallback): WebAttribute; Difference：onInputmethodAttached(callback: OnInputmethodAttachedCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：keyboardAppearance(mode: WebKeyboardAppearanceMode): WebAttribute; Difference：keyboardAppearance(mode: WebKeyboardAppearanceMode): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum ScrollbarLayoutPolicy Difference：declare enum ScrollbarLayoutPolicy | component/web.d.ts |
| API added | NA | Class Name：ScrollbarLayoutPolicy； API declaration：CONTENT = 0 Difference：CONTENT = 0 | component/web.d.ts |
| API added | NA | Class Name：ScrollbarLayoutPolicy； API declaration：SYSTEM = 1 Difference：SYSTEM = 1 | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum ScrollDirectionalLockType Difference：declare enum ScrollDirectionalLockType | component/web.d.ts |
| API added | NA | Class Name：ScrollDirectionalLockType； API declaration：ALL = 0 Difference：ALL = 0 | component/web.d.ts |
| API added | NA | Class Name：ScrollDirectionalLockType； API declaration：NESTED_SCROLL = 1 Difference：NESTED_SCROLL = 1 | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：type OnCreateAISession = (id: string, params: string, result: OnAISessionCallback) => boolean; Difference：type OnCreateAISession = (id: string, params: string, result: OnAISessionCallback) => boolean; | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：type OnExecuteAIAction = (id: string, params: string, result: OnAISessionCallback) => void; Difference：type OnExecuteAIAction = (id: string, params: string, result: OnAISessionCallback) => void; | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：type OnDestroyAISession = (id: string) => void; Difference：type OnDestroyAISession = (id: string) => void; | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：declare interface AISessionEvent Difference：declare interface AISessionEvent | component/web.d.ts |
| API added | NA | Class Name：AISessionEvent； API declaration：aiSessionType: AISessionType; Difference：aiSessionType: AISessionType; | component/web.d.ts |
| API added | NA | Class Name：AISessionEvent； API declaration：onCreateAISession: OnCreateAISession; Difference：onCreateAISession: OnCreateAISession; | component/web.d.ts |
| API added | NA | Class Name：AISessionEvent； API declaration：onExecuteAIAction: OnExecuteAIAction; Difference：onExecuteAIAction: OnExecuteAIAction; | component/web.d.ts |
| API added | NA | Class Name：AISessionEvent； API declaration：onDestroyAISession: OnDestroyAISession; Difference：onDestroyAISession: OnDestroyAISession; | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum AISessionType Difference：declare enum AISessionType | component/web.d.ts |
| API added | NA | Class Name：AISessionType； API declaration：TRANSLATOR = 1 Difference：TRANSLATOR = 1 | component/web.d.ts |
| API added | NA | Class Name：AISessionType； API declaration：LANGUAGE_DETECTOR = 2 Difference：LANGUAGE_DETECTOR = 2 | component/web.d.ts |
| API added | NA | Class Name：AISessionType； API declaration：SUMMARIZER = 3 Difference：SUMMARIZER = 3 | component/web.d.ts |
| API added | NA | Class Name：AISessionType； API declaration：WRITER = 4 Difference：WRITER = 4 | component/web.d.ts |
| API added | NA | Class Name：AISessionType； API declaration：REWRITER = 5 Difference：REWRITER = 5 | component/web.d.ts |
| API added | NA | Class Name：AISessionType； API declaration：PROMPT = 6 Difference：PROMPT = 6 | component/web.d.ts |
| API added | NA | Class Name：AISessionType； API declaration：PROOFREADER = 7 Difference：PROOFREADER = 7 | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum AISessionResultType Difference：declare enum AISessionResultType | component/web.d.ts |
| API added | NA | Class Name：AISessionResultType； API declaration：SUCCESS = 0 Difference：SUCCESS = 0 | component/web.d.ts |
| API added | NA | Class Name：AISessionResultType； API declaration：FAILURE = 1 Difference：FAILURE = 1 | component/web.d.ts |
| API added | NA | Class Name：AISessionResultType； API declaration：RUNNING = 2 Difference：RUNNING = 2 | component/web.d.ts |
| API added | NA | Class Name：global； API declaration：type OnAISessionCallback = (state: AISessionResultType, content: string) => void; Difference：type OnAISessionCallback = (state: AISessionResultType, content: string) => void; | component/web.d.ts |
