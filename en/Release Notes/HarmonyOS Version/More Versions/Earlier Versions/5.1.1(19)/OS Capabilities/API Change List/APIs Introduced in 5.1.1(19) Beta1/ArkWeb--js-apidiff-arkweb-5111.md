---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-5111
fileName: js-apidiff-arkweb-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API updated to support for atomic services | Class Name: webview; API declaration: enum ProxySchemeFilter Difference: NA | Class Name: webview; API declaration: enum ProxySchemeFilter Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxySchemeFilter; API declaration: MATCH_ALL_SCHEMES = 0 Difference: NA | Class Name: ProxySchemeFilter; API declaration: MATCH_ALL_SCHEMES = 0 Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxySchemeFilter; API declaration: MATCH_HTTP = 1 Difference: NA | Class Name: ProxySchemeFilter; API declaration: MATCH_HTTP = 1 Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxySchemeFilter; API declaration: MATCH_HTTPS = 2 Difference: NA | Class Name: ProxySchemeFilter; API declaration: MATCH_HTTPS = 2 Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: webview; API declaration: class ProxyConfig Difference: NA | Class Name: webview; API declaration: class ProxyConfig Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: insertBypassRule(bypassRule: string): void; Difference: NA | Class Name: ProxyConfig; API declaration: insertBypassRule(bypassRule: string): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: insertDirectRule(schemeFilter?: ProxySchemeFilter): void; Difference: NA | Class Name: ProxyConfig; API declaration: insertDirectRule(schemeFilter?: ProxySchemeFilter): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: insertProxyRule(proxyRule: string, schemeFilter?: ProxySchemeFilter): void; Difference: NA | Class Name: ProxyConfig; API declaration: insertProxyRule(proxyRule: string, schemeFilter?: ProxySchemeFilter): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: bypassHostnamesWithoutPeriod(): void; Difference: NA | Class Name: ProxyConfig; API declaration: bypassHostnamesWithoutPeriod(): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: clearImplicitRules(): void; Difference: NA | Class Name: ProxyConfig; API declaration: clearImplicitRules(): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: enableReverseBypass(reverse: boolean): void; Difference: NA | Class Name: ProxyConfig; API declaration: enableReverseBypass(reverse: boolean): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: getBypassRules(): Array<string>; Difference: NA | Class Name: ProxyConfig; API declaration: getBypassRules(): Array<string>; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: getProxyRules(): Array<ProxyRule>; Difference: NA | Class Name: ProxyConfig; API declaration: getProxyRules(): Array<ProxyRule>; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyConfig; API declaration: isReverseBypassEnabled(): boolean; Difference: NA | Class Name: ProxyConfig; API declaration: isReverseBypassEnabled(): boolean; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: webview; API declaration: class ProxyRule Difference: NA | Class Name: webview; API declaration: class ProxyRule Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyRule; API declaration: getSchemeFilter(): ProxySchemeFilter; Difference: NA | Class Name: ProxyRule; API declaration: getSchemeFilter(): ProxySchemeFilter; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyRule; API declaration: getUrl(): string; Difference: NA | Class Name: ProxyRule; API declaration: getUrl(): string; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: webview; API declaration: type OnProxyConfigChangeCallback = () => void; Difference: NA | Class Name: webview; API declaration: type OnProxyConfigChangeCallback = () => void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: webview; API declaration: class ProxyController Difference: NA | Class Name: webview; API declaration: class ProxyController Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyController; API declaration: static applyProxyOverride(proxyConfig: ProxyConfig, callback: OnProxyConfigChangeCallback): void; Difference: NA | Class Name: ProxyController; API declaration: static applyProxyOverride(proxyConfig: ProxyConfig, callback: OnProxyConfigChangeCallback): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
| API updated to support for atomic services | Class Name: ProxyController; API declaration: static removeProxyOverride(callback: OnProxyConfigChangeCallback): void; Difference: NA | Class Name: ProxyController; API declaration: static removeProxyOverride(callback: OnProxyConfigChangeCallback): void; Difference: atomicservice | api/@ohos.web.webview.d.ts |
