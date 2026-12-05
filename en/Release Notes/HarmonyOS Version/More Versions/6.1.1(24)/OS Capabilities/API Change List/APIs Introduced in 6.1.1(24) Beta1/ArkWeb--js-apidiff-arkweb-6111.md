---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6111
fileName: js-apidiff-arkweb-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: WebviewController; API declaration: runJavaScript(script: string): Promise<string>; Difference: NA | Class Name: WebviewController; API declaration: runJavaScript(script: string): Promise<string>; Difference: 17100003 | api/@ohos.web.webview.d.ts |
| Error code added | Class Name: WebviewController; API declaration: runJavaScript(script: string, callback: AsyncCallback<string>): void; Difference: NA | Class Name: WebviewController; API declaration: runJavaScript(script: string, callback: AsyncCallback<string>): void; Difference: 17100003 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: static setUserAgentClientHintsEnabled(enabled: boolean): void; Difference: static setUserAgentClientHintsEnabled(enabled: boolean): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: static getUserAgentClientHintsEnabled(): boolean; Difference: static getUserAgentClientHintsEnabled(): boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: setUserAgentMetadata(userAgent: string, metaData: UserAgentMetadata): void; Difference: setUserAgentMetadata(userAgent: string, metaData: UserAgentMetadata): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebviewController; API declaration: getUserAgentMetadata(userAgent: string): UserAgentMetadata; Difference: getUserAgentMetadata(userAgent: string): UserAgentMetadata; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: enum UserAgentFormFactor Difference: enum UserAgentFormFactor | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentFormFactor; API declaration: AUTOMOTIVE = 'Automotive' Difference: AUTOMOTIVE = 'Automotive' | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentFormFactor; API declaration: DESKTOP = 'Desktop' Difference: DESKTOP = 'Desktop' | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentFormFactor; API declaration: MOBILE = 'Mobile' Difference: MOBILE = 'Mobile' | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentFormFactor; API declaration: EINK = 'EInk' Difference: EINK = 'EInk' | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentFormFactor; API declaration: TABLET = 'Tablet' Difference: TABLET = 'Tablet' | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentFormFactor; API declaration: WATCH = 'Watch' Difference: WATCH = 'Watch' | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentFormFactor; API declaration: XR = 'XR' Difference: XR = 'XR' | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: class UserAgentBrandVersion Difference: class UserAgentBrandVersion | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentBrandVersion; API declaration: setBrand(brand: string): void; Difference: setBrand(brand: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentBrandVersion; API declaration: getBrand(): string; Difference: getBrand(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentBrandVersion; API declaration: setMajorVersion(majorVersion: string): void; Difference: setMajorVersion(majorVersion: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentBrandVersion; API declaration: getMajorVersion(): string; Difference: getMajorVersion(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentBrandVersion; API declaration: setFullVersion(fullVersion: string): void; Difference: setFullVersion(fullVersion: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentBrandVersion; API declaration: getFullVersion(): string; Difference: getFullVersion(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: class UserAgentMetadata Difference: class UserAgentMetadata | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setBrandVersionList(brandVersionList: Array<UserAgentBrandVersion>): void; Difference: setBrandVersionList(brandVersionList: Array<UserAgentBrandVersion>): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getBrandVersionList(): Array<UserAgentBrandVersion>; Difference: getBrandVersionList(): Array<UserAgentBrandVersion>; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setArchitecture(arch: string): void; Difference: setArchitecture(arch: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getArchitecture(): string; Difference: getArchitecture(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setBitness(bitness: string): void; Difference: setBitness(bitness: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getBitness(): string; Difference: getBitness(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setFormFactors(formFactors: Array<UserAgentFormFactor>): void; Difference: setFormFactors(formFactors: Array<UserAgentFormFactor>): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getFormFactors(): Array<UserAgentFormFactor>; Difference: getFormFactors(): Array<UserAgentFormFactor>; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setFullVersion(fullVersion: string): void; Difference: setFullVersion(fullVersion: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getFullVersion(): string; Difference: getFullVersion(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setMobile(isMobile: boolean): void; Difference: setMobile(isMobile: boolean): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getMobile(): boolean; Difference: getMobile(): boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setModel(model: string): void; Difference: setModel(model: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getModel(): string; Difference: getModel(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setPlatform(platform: string): void; Difference: setPlatform(platform: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getPlatform(): string; Difference: getPlatform(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setPlatformVersion(platformVersion: string): void; Difference: setPlatformVersion(platformVersion: string): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getPlatformVersion(): string; Difference: getPlatformVersion(): string; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: setWow64(isWow64: boolean): void; Difference: setWow64(isWow64: boolean): void; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: UserAgentMetadata; API declaration: getWow64(): boolean; Difference: getWow64(): boolean; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: WebContextMenuResult; API declaration: saveImage(): void; Difference: saveImage(): void; | component/web.d.ts |
| API added | NA | Class Name: WebAttribute; API declaration: enableDefaultContextMenu(enable: boolean): WebAttribute; Difference: enableDefaultContextMenu(enable: boolean): WebAttribute; | component/web.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: WebviewController; API declaration: refresh(): void; Difference: refresh(): void; | Class Name: WebviewController; API declaration: refresh(ignoreCache: boolean): void; Difference: refresh(ignoreCache: boolean): void; | api/@ohos.web.webview.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: WebviewController; API declaration: setUrlTrustList(urlTrustList: string): void; Difference: setUrlTrustList(urlTrustList: string): void; | Class Name: WebviewController; API declaration: setUrlTrustList(urlTrustList: string, allowOpaqueOrigin: boolean, supportWildcard: boolean): void; Difference: setUrlTrustList(urlTrustList: string, allowOpaqueOrigin: boolean, supportWildcard: boolean): void; | api/@ohos.web.webview.d.ts |
