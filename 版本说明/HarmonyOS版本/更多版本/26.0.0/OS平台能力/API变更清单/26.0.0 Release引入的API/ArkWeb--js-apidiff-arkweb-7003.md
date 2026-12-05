---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkweb-7003
fileName: js-apidiff-arkweb-7003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Release引入的API"
updated: "2026-11-30 09:44:16"
---
# ArkWeb

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：WebviewController； API声明：getSubframeErrorPageEnabled(): boolean; 差异内容：getSubframeErrorPageEnabled(): boolean; | api/@ohos.web.webview.d.ts |
| 新增API | NA | 类名：WebAttribute； API声明：enableMediaNetworkProxy(enabled: boolean): WebAttribute; 差异内容：enableMediaNetworkProxy(enabled: boolean): WebAttribute; | component/web.d.ts |
| 类新增同名方法且参数类型与已有的参数类型范围是包含关系 | 类名：WebCookieManager； API声明：static fetchCookieSync(url: string, incognito?: boolean): string; 差异内容：static fetchCookieSync(url: string, incognito?: boolean): string; | 类名：WebCookieManager； API声明：static fetchCookieSync(url: string, incognito?: boolean, includePartitionedCookies?: boolean): string; 差异内容：static fetchCookieSync(url: string, incognito?: boolean, includePartitionedCookies?: boolean): string; | api/@ohos.web.webview.d.ts |
| 类新增同名方法且参数类型与已有的参数类型范围是包含关系 | 类名：WebviewController； API声明：setErrorPageEnabled(enable: boolean): void; 差异内容：setErrorPageEnabled(enable: boolean): void; | 类名：WebviewController； API声明：setErrorPageEnabled(enable: boolean, includeSubframe: boolean): void; 差异内容：setErrorPageEnabled(enable: boolean, includeSubframe: boolean): void; | api/@ohos.web.webview.d.ts |
| 类新增同名方法且参数类型与已有的参数类型范围不是包含关系 | 类名：WebCookieManager； API声明：static fetchCookie(url: string, callback: AsyncCallback<string>): void; 差异内容：static fetchCookie(url: string, callback: AsyncCallback<string>): void; | 类名：WebCookieManager； API声明：static fetchCookie(url: string, incognito: boolean, includePartitionedCookies: boolean): Promise<string>; 差异内容：static fetchCookie(url: string, incognito: boolean, includePartitionedCookies: boolean): Promise<string>; | api/@ohos.web.webview.d.ts |
