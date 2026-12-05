---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6021
fileName: js-apidiff-arkweb-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: WebviewController; API declaration: static prefetchResource(request: RequestInfo, additionalHeaders?: Array<WebHeader>, cacheKey?: string, cacheValidTime?: number): void; Difference: 401 | Class Name: WebviewController; API declaration: static prefetchResource(request: RequestInfo, additionalHeaders?: Array<WebHeader>, cacheKey?: string, cacheValidTime?: number): void; Difference: NA | api/@ohos.web.webview.d.ts |
| Error code deleted | Class Name: WebviewController; API declaration: injectOfflineResources(resourceMaps: Array<OfflineResourceMap>): void; Difference: 401 | Class Name: WebviewController; API declaration: injectOfflineResources(resourceMaps: Array<OfflineResourceMap>): void; Difference: NA | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebCookieManager; API declaration: static setLazyInitializeWebEngine(lazy: boolean): void; Difference: static setLazyInitializeWebEngine(lazy: boolean): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: JsMessageExt; API declaration: getErrorDescription(): string \| null; Difference: getErrorDescription(): string \| null; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: enum WebSoftKeyboardBehaviorMode Difference: enum WebSoftKeyboardBehaviorMode | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebSoftKeyboardBehaviorMode; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebSoftKeyboardBehaviorMode; API declaration: DISABLE_AUTO_KEYBOARD_ON_ACTIVE = 1 Difference: DISABLE_AUTO_KEYBOARD_ON_ACTIVE = 1 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: setSoftKeyboardBehaviorMode(mode: WebSoftKeyboardBehaviorMode): void; Difference: setSoftKeyboardBehaviorMode(mode: WebSoftKeyboardBehaviorMode): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: global; API declaration: type OnVerifyPinCallback = (verifyPinEvent: VerifyPinEvent) => void; Difference: type OnVerifyPinCallback = (verifyPinEvent: VerifyPinEvent) => void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum WebRotateEffect Difference: declare enum WebRotateEffect | component/web.d.ts |
| API added | NA | Class Name: WebRotateEffect; API declaration: TOPLEFT_EFFECT = 0 Difference: TOPLEFT_EFFECT = 0 | component/web.d.ts |
| API added | NA | Class Name: WebRotateEffect; API declaration: RESIZE_COVER_EFFECT = 1 Difference: RESIZE_COVER_EFFECT = 1 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare class VerifyPinHandler Difference: declare class VerifyPinHandler | component/web.d.ts |
| API added | NA | Class Name: VerifyPinHandler; API declaration: confirm(result: PinVerifyResult): void; Difference: confirm(result: PinVerifyResult): void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum ContextMenuDataMediaType Difference: declare enum ContextMenuDataMediaType | component/web.d.ts |
| API added | NA | Class Name: ContextMenuDataMediaType; API declaration: NONE = 0 Difference: NONE = 0 | component/web.d.ts |
| API added | NA | Class Name: ContextMenuDataMediaType; API declaration: IMAGE = 1 Difference: IMAGE = 1 | component/web.d.ts |
| API added | NA | Class Name: ContextMenuDataMediaType; API declaration: VIDEO = 2 Difference: VIDEO = 2 | component/web.d.ts |
| API added | NA | Class Name: ContextMenuDataMediaType; API declaration: AUDIO = 3 Difference: AUDIO = 3 | component/web.d.ts |
| API added | NA | Class Name: ContextMenuDataMediaType; API declaration: CANVAS = 4 Difference: CANVAS = 4 | component/web.d.ts |
| API added | NA | Class Name: WebContextMenuParam; API declaration: getContextMenuMediaType(): ContextMenuDataMediaType; Difference: getContextMenuMediaType(): ContextMenuDataMediaType; | component/web.d.ts |
| API added | NA | Class Name: WebOptions; API declaration: emulateTouchFromMouseEvent?: boolean; Difference: emulateTouchFromMouseEvent?: boolean; | component/web.d.ts |
| API added | NA | Class Name: OnRefreshAccessedHistoryEvent; API declaration: isMainFrame?: boolean; Difference: isMainFrame?: boolean; | component/web.d.ts |
| API added | NA | Class Name: WebKeyboardAvoidMode; API declaration: RETURN_TO_UICONTEXT = 3 Difference: RETURN_TO_UICONTEXT = 3 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface BlankScreenDetails Difference: declare interface BlankScreenDetails | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetails; API declaration: detectedContentfulNodesCount?: number; Difference: detectedContentfulNodesCount?: number; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum DetectedBlankScreenReason Difference: declare enum DetectedBlankScreenReason | component/web.d.ts |
| API added | NA | Class Name: DetectedBlankScreenReason; API declaration: NO_CONTENTFUL_NODES = 0 Difference: NO_CONTENTFUL_NODES = 0 | component/web.d.ts |
| API added | NA | Class Name: DetectedBlankScreenReason; API declaration: SUB_THRESHOLD_CONTENTFUL_NODES = 1 Difference: SUB_THRESHOLD_CONTENTFUL_NODES = 1 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface BlankScreenDetectionEventInfo Difference: declare interface BlankScreenDetectionEventInfo | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionEventInfo; API declaration: url: string; Difference: url: string; | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionEventInfo; API declaration: blankScreenReason: DetectedBlankScreenReason; Difference: blankScreenReason: DetectedBlankScreenReason; | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionEventInfo; API declaration: blankScreenDetails?: BlankScreenDetails; Difference: blankScreenDetails?: BlankScreenDetails; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: type OnDetectBlankScreenCallback = (event: BlankScreenDetectionEventInfo) => void; Difference: type OnDetectBlankScreenCallback = (event: BlankScreenDetectionEventInfo) => void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum BlankScreenDetectionMethod Difference: declare enum BlankScreenDetectionMethod | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionMethod; API declaration: DETECTION_CONTENTFUL_NODES_SEVENTEEN = 0 Difference: DETECTION_CONTENTFUL_NODES_SEVENTEEN = 0 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface BlankScreenDetectionConfig Difference: declare interface BlankScreenDetectionConfig | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionConfig; API declaration: enable: boolean; Difference: enable: boolean; | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionConfig; API declaration: detectionTiming?: number[]; Difference: detectionTiming?: number[]; | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionConfig; API declaration: detectionMethods?: BlankScreenDetectionMethod[]; Difference: detectionMethods?: BlankScreenDetectionMethod[]; | component/web.d.ts |
| API added | NA | Class Name: BlankScreenDetectionConfig; API declaration: contentfulNodesCountThreshold?: number; Difference: contentfulNodesCountThreshold?: number; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: rotateRenderEffect(effect: WebRotateEffect): WebAttribute; Difference: rotateRenderEffect(effect: WebRotateEffect): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onVerifyPin(callback: OnVerifyPinCallback): WebAttribute; Difference: onVerifyPin(callback: OnVerifyPinCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: zoomControlAccess(zoomControlAccess: boolean): WebAttribute; Difference: zoomControlAccess(zoomControlAccess: boolean): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: backToTop(backToTop: boolean): WebAttribute; Difference: backToTop(backToTop: boolean): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: onDetectedBlankScreen(callback: OnDetectBlankScreenCallback): WebAttribute; Difference: onDetectedBlankScreen(callback: OnDetectBlankScreenCallback): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: blankScreenDetectionConfig(detectConfig: BlankScreenDetectionConfig): WebAttribute; Difference: blankScreenDetectionConfig(detectConfig: BlankScreenDetectionConfig): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: enableSelectedDataDetector(enable: boolean): WebAttribute; Difference: enableSelectedDataDetector(enable: boolean): WebAttribute; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface VerifyPinEvent Difference: declare interface VerifyPinEvent | component/web.d.ts |
| API added | NA | Class Name: VerifyPinEvent; API declaration: handler: VerifyPinHandler; Difference: handler: VerifyPinHandler; | component/web.d.ts |
| API added | NA | Class Name: VerifyPinEvent; API declaration: identity: string; Difference: identity: string; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum PinVerifyResult Difference: declare enum PinVerifyResult | component/web.d.ts |
| API added | NA | Class Name: PinVerifyResult; API declaration: PIN_VERIFICATION_SUCCESS = 0 Difference: PIN_VERIFICATION_SUCCESS = 0 | component/web.d.ts |
| API added | NA | Class Name: PinVerifyResult; API declaration: PIN_VERIFICATION_FAILED = 1 Difference: PIN_VERIFICATION_FAILED = 1 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum CredentialType Difference: declare enum CredentialType | component/web.d.ts |
| API added | NA | Class Name: CredentialType; API declaration: CREDENTIAL_USER = 2 Difference: CREDENTIAL_USER = 2 | component/web.d.ts |
| API added | NA | Class Name: CredentialType; API declaration: CREDENTIAL_APP = 3 Difference: CREDENTIAL_APP = 3 | component/web.d.ts |
| API added | NA | Class Name: CredentialType; API declaration: CREDENTIAL_UKEY = 4 Difference: CREDENTIAL_UKEY = 4 | component/web.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: ClientAuthenticationHandler; API declaration: confirm(authUri: string): void; Difference: confirm(authUri: string): void; | Class Name: ClientAuthenticationHandler; API declaration: confirm(identity: string, credentialTypeOrCertChainFile: CredentialType \| string): void; Difference: confirm(identity: string, credentialTypeOrCertChainFile: CredentialType \| string): void; | component/web.d.ts |
