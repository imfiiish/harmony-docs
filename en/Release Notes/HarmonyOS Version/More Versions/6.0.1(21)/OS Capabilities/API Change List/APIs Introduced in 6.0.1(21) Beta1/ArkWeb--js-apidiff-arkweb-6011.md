---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6011
fileName: js-apidiff-arkweb-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: WebviewController; API declaration: static setUserAgentForHosts(userAgent: string, hosts: Array<string>): void; Difference: 401 | Class Name: WebviewController; API declaration: static setUserAgentForHosts(userAgent: string, hosts: Array<string>): void; Difference: NA | api/@ohos.web.webview.d.ts |
| API deprecated version changed | Class Name: global; API declaration: declare enum HitTestType Difference: NA | Class Name: global; API declaration: declare enum HitTestType Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: EditText = 0 Difference: NA | Class Name: HitTestType; API declaration: EditText = 0 Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: Email = 1 Difference: NA | Class Name: HitTestType; API declaration: Email = 1 Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: HttpAnchor = 2 Difference: NA | Class Name: HitTestType; API declaration: HttpAnchor = 2 Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: HttpAnchorImg = 3 Difference: NA | Class Name: HitTestType; API declaration: HttpAnchorImg = 3 Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: Img = 4 Difference: NA | Class Name: HitTestType; API declaration: Img = 4 Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: Map = 5 Difference: NA | Class Name: HitTestType; API declaration: Map = 5 Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: Phone = 6 Difference: NA | Class Name: HitTestType; API declaration: Phone = 6 Difference: 21 | component/web.d.ts |
| API deprecated version changed | Class Name: HitTestType; API declaration: Unknown = 7 Difference: NA | Class Name: HitTestType; API declaration: Unknown = 7 Difference: 21 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: type OnNativeEmbedObjectParamChangeCallback = (event: NativeEmbedParamDataInfo) => void; Difference: type OnNativeEmbedObjectParamChangeCallback = (event: NativeEmbedParamDataInfo) => void; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum NativeEmbedParamStatus Difference: declare enum NativeEmbedParamStatus | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamStatus; API declaration: ADD = 0 Difference: ADD = 0 | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamStatus; API declaration: UPDATE = 1 Difference: UPDATE = 1 | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamStatus; API declaration: DELETE = 2 Difference: DELETE = 2 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface NativeEmbedParamItem Difference: declare interface NativeEmbedParamItem | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamItem; API declaration: status: NativeEmbedParamStatus; Difference: status: NativeEmbedParamStatus; | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamItem; API declaration: id: string; Difference: id: string; | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamItem; API declaration: name?: string; Difference: name?: string; | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamItem; API declaration: value?: string; Difference: value?: string; | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface NativeEmbedParamDataInfo Difference: declare interface NativeEmbedParamDataInfo | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamDataInfo; API declaration: embedId: string; Difference: embedId: string; | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamDataInfo; API declaration: objectAttributeId?: string; Difference: objectAttributeId?: string; | component/web.d.ts |
| API added | NA | Class Name: NativeEmbedParamDataInfo; API declaration: paramItems?: Array<NativeEmbedParamItem>; Difference: paramItems?: Array<NativeEmbedParamItem>; | component/web.d.ts |
| API added | NA | Class Name: WebElementType; API declaration: TEXT = 3 Difference: TEXT = 3 | component/web.d.ts |
| API added | NA | Class Name: WebResponseType; API declaration: RIGHT_CLICK = 2 Difference: RIGHT_CLICK = 2 | component/web.d.ts |
| API added | NA | Class Name: global; API declaration: export interface ConnectionInfo Difference: export interface ConnectionInfo | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: ConnectionInfo; API declaration: connectionId: number; Difference: connectionId: number; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: ConnectionInfo; API declaration: bundleName: string; Difference: bundleName: string; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: ConnectionInfo; API declaration: extensionOrigin: string; Difference: extensionOrigin: string; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: ConnectionInfo; API declaration: fdRead: number; Difference: fdRead: number; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: ConnectionInfo; API declaration: fdWrite: number; Difference: fdWrite: number; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export default class WebNativeMessagingExtensionAbility Difference: export default class WebNativeMessagingExtensionAbility | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: WebNativeMessagingExtensionAbility; API declaration: context: WebNativeMessagingExtensionContext; Difference: context: WebNativeMessagingExtensionContext; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: WebNativeMessagingExtensionAbility; API declaration: onConnectNative(info: ConnectionInfo): void; Difference: onConnectNative(info: ConnectionInfo): void; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: WebNativeMessagingExtensionAbility; API declaration: onDisconnectNative(info: ConnectionInfo): void; Difference: onDisconnectNative(info: ConnectionInfo): void; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: WebNativeMessagingExtensionAbility; API declaration: onDestroy(): void; Difference: onDestroy(): void; | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export default class WebNativeMessagingExtensionContext Difference: export default class WebNativeMessagingExtensionContext | api/@ohos.web.WebNativeMessagingExtensionContext.d.ts |
| API added | NA | Class Name: WebNativeMessagingExtensionContext; API declaration: startAbility(want: Want, options?: StartOptions): Promise<void>; Difference: startAbility(want: Want, options?: StartOptions): Promise<void>; | api/@ohos.web.WebNativeMessagingExtensionContext.d.ts |
| API added | NA | Class Name: WebNativeMessagingExtensionContext; API declaration: terminateSelf(): Promise<void>; Difference: terminateSelf(): Promise<void>; | api/@ohos.web.WebNativeMessagingExtensionContext.d.ts |
| API added | NA | Class Name: WebNativeMessagingExtensionContext; API declaration: stopNativeConnection(connectionId: number): Promise<void>; Difference: stopNativeConnection(connectionId: number): Promise<void>; | api/@ohos.web.WebNativeMessagingExtensionContext.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace webNativeMessagingExtensionManager Difference: declare namespace webNativeMessagingExtensionManager | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: webNativeMessagingExtensionManager; API declaration: interface ConnectionNativeInfo Difference: interface ConnectionNativeInfo | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: ConnectionNativeInfo; API declaration: connectionId: number; Difference: connectionId: number; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: ConnectionNativeInfo; API declaration: bundleName: string; Difference: bundleName: string; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: ConnectionNativeInfo; API declaration: extensionOrigin: string; Difference: extensionOrigin: string; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: ConnectionNativeInfo; API declaration: extensionPid: number; Difference: extensionPid: number; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: webNativeMessagingExtensionManager; API declaration: export enum NmErrorCode Difference: export enum NmErrorCode | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: NmErrorCode; API declaration: PERMISSION_DENY = 17100203 Difference: PERMISSION_DENY = 17100203 | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: NmErrorCode; API declaration: WANT_CONTENT_ERROR = 17100202 Difference: WANT_CONTENT_ERROR = 17100202 | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: NmErrorCode; API declaration: INNER_ERROR = 17100201 Difference: INNER_ERROR = 17100201 | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: webNativeMessagingExtensionManager; API declaration: interface WebExtensionConnectionCallback Difference: interface WebExtensionConnectionCallback | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: WebExtensionConnectionCallback; API declaration: onConnect(connection: ConnectionNativeInfo): void; Difference: onConnect(connection: ConnectionNativeInfo): void; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: WebExtensionConnectionCallback; API declaration: onDisconnect(connection: ConnectionNativeInfo): void; Difference: onDisconnect(connection: ConnectionNativeInfo): void; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: WebExtensionConnectionCallback; API declaration: onFailed(code: NmErrorCode, errMsg: string): void; Difference: onFailed(code: NmErrorCode, errMsg: string): void; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: webNativeMessagingExtensionManager; API declaration: function connectNative(context: UIAbilityContext, want: Want, callback: WebExtensionConnectionCallback): number; Difference: function connectNative(context: UIAbilityContext, want: Want, callback: WebExtensionConnectionCallback): number; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: webNativeMessagingExtensionManager; API declaration: function disconnectNative(connectionId: number): Promise<void>; Difference: function disconnectNative(connectionId: number): Promise<void>; | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| API added | NA | Class Name: webview; API declaration: enum SiteIsolationMode Difference: enum SiteIsolationMode | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: SiteIsolationMode; API declaration: PARTIAL = 0 Difference: PARTIAL = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: SiteIsolationMode; API declaration: STRICT = 1 Difference: STRICT = 1 | api/@ohos.web.webview.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.web.WebNativeMessagingExtensionAbility.d.ts Difference: ArkWeb | api/@ohos.web.WebNativeMessagingExtensionAbility.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.web.WebNativeMessagingExtensionContext.d.ts Difference: ArkWeb | api/@ohos.web.WebNativeMessagingExtensionContext.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.web.webNativeMessagingExtensionManager.d.ts Difference: ArkWeb | api/@ohos.web.webNativeMessagingExtensionManager.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static setAutoPreconnect(enabled: boolean): void; Difference: static setAutoPreconnect(enabled: boolean): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static isAutoPreconnectEnabled(): boolean; Difference: static isAutoPreconnectEnabled(): boolean; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static setSocketIdleTimeout(timeout: number): void; Difference: static setSocketIdleTimeout(timeout: number): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static setSiteIsolationMode(mode: SiteIsolationMode): void; Difference: static setSiteIsolationMode(mode: SiteIsolationMode): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static getSiteIsolationMode(): SiteIsolationMode; Difference: static getSiteIsolationMode(): SiteIsolationMode; | api/@ohos.web.webview.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: WebviewController; API declaration: static customizeSchemes(schemes: Array<WebCustomScheme>): void; Difference: static customizeSchemes(schemes: Array<WebCustomScheme>): void; | Class Name: WebviewController; API declaration: static customizeSchemes(schemes: Array<WebCustomScheme>, lazyInitWebEngine: boolean): void; Difference: static customizeSchemes(schemes: Array<WebCustomScheme>, lazyInitWebEngine: boolean): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: onNativeEmbedObjectParamChange(callback: OnNativeEmbedObjectParamChangeCallback): WebAttribute; Difference: onNativeEmbedObjectParamChange(callback: OnNativeEmbedObjectParamChangeCallback): WebAttribute; | component/web.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebAttribute; API declaration: forceEnableZoom(enable: boolean): WebAttribute; Difference: forceEnableZoom(enable: boolean): WebAttribute; | component/web.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SelectionMenuOptionsExt; API declaration: onMenuShow?: Callback<void>; Difference: onMenuShow?: Callback<void>; | component/web.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SelectionMenuOptionsExt; API declaration: onMenuHide?: Callback<void>; Difference: onMenuHide?: Callback<void>; | component/web.d.ts |
