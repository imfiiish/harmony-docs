---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkweb-26011
fileName: js-apidiff-arkweb-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# ArkWeb

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：WebSchemeHandlerResponse； API声明：setCustomErrorCode(customErrorCode: number): void; 差异内容：setCustomErrorCode(customErrorCode: number): void; | api/@ohos.web.webview.d.ts |
| 新增API | NA | 类名：WebSchemeHandlerResponse； API声明：getCustomErrorCode(): number; 差异内容：getCustomErrorCode(): number; | api/@ohos.web.webview.d.ts |
| 新增API | NA | 类名：WebResourceResponse； API声明：setResponseBody(data: string \| number \| Resource \| ArrayBuffer): void; 差异内容：setResponseBody(data: string \| number \| Resource \| ArrayBuffer): void; | component/web.d.ts |
| 新增API | NA | 类名：WebResourceError； API声明：getCustomErrorCode(): number; 差异内容：getCustomErrorCode(): number; | component/web.d.ts |
| 新增API | NA | 类名：global； API声明：declare enum BlankScreenReason 差异内容：declare enum BlankScreenReason | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：DNS_RESOLVE_FAILED = 101 差异内容：DNS_RESOLVE_FAILED = 101 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：REQUEST_TIMED_OUT = 102 差异内容：REQUEST_TIMED_OUT = 102 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：CONNECTION_REFUSED = 103 差异内容：CONNECTION_REFUSED = 103 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：CONNECTION_RESET = 104 差异内容：CONNECTION_RESET = 104 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：SSL_ERROR = 105 差异内容：SSL_ERROR = 105 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：CERT_ERROR = 106 差异内容：CERT_ERROR = 106 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：INTERNET_DISCONNECTED = 107 差异内容：INTERNET_DISCONNECTED = 107 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：REDIRECT_LOOP = 108 差异内容：REDIRECT_LOOP = 108 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：PROXY_ERROR = 109 差异内容：PROXY_ERROR = 109 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：OTHER_NETWORK_ERROR = 199 差异内容：OTHER_NETWORK_ERROR = 199 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：MAIN_DOC_EMPTY = 201 差异内容：MAIN_DOC_EMPTY = 201 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：HTTP_4XX_ERROR = 202 差异内容：HTTP_4XX_ERROR = 202 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：HTTP_5XX_ERROR = 203 差异内容：HTTP_5XX_ERROR = 203 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：JS_GLOBAL_BUNDLE_LOAD_FAILED = 210 差异内容：JS_GLOBAL_BUNDLE_LOAD_FAILED = 210 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：CSS_LOAD_FAILED = 211 差异内容：CSS_LOAD_FAILED = 211 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：MULTI_RESOURCE_LOAD_FAILED = 212 差异内容：MULTI_RESOURCE_LOAD_FAILED = 212 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：CORS_BLOCKED = 213 差异内容：CORS_BLOCKED = 213 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：CSP_BLOCKED = 214 差异内容：CSP_BLOCKED = 214 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：MIXED_CONTENT_BLOCKED = 215 差异内容：MIXED_CONTENT_BLOCKED = 215 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：JS_RUNTIME_ERROR = 301 差异内容：JS_RUNTIME_ERROR = 301 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：NO_FIRST_CONTENTFUL_PAINT = 312 差异内容：NO_FIRST_CONTENTFUL_PAINT = 312 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：RENDERER_CRASHED = 401 差异内容：RENDERER_CRASHED = 401 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：RENDERER_KILLED = 402 差异内容：RENDERER_KILLED = 402 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：GPU_PROCESS_CRASHED = 403 差异内容：GPU_PROCESS_CRASHED = 403 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：GPU_PROCESS_WATCHDOG_TIMEOUT = 404 差异内容：GPU_PROCESS_WATCHDOG_TIMEOUT = 404 | component/web.d.ts |
| 新增API | NA | 类名：BlankScreenReason； API声明：WEB_VIEW_ZERO_SIZE = 501 差异内容：WEB_VIEW_ZERO_SIZE = 501 | component/web.d.ts |
| 新增API | NA | 类名：global； API声明：declare interface MonitoredBlankScreenEventInfo 差异内容：declare interface MonitoredBlankScreenEventInfo | component/web.d.ts |
| 新增API | NA | 类名：MonitoredBlankScreenEventInfo； API声明：url: string; 差异内容：url: string; | component/web.d.ts |
| 新增API | NA | 类名：MonitoredBlankScreenEventInfo； API声明：reason: BlankScreenReason; 差异内容：reason: BlankScreenReason; | component/web.d.ts |
| 新增API | NA | 类名：MonitoredBlankScreenEventInfo； API声明：extraMsg: string; 差异内容：extraMsg: string; | component/web.d.ts |
| 新增API | NA | 类名：global； API声明：type OnMonitorBlankScreenCallback = (event: MonitoredBlankScreenEventInfo) => void; 差异内容：type OnMonitorBlankScreenCallback = (event: MonitoredBlankScreenEventInfo) => void; | component/web.d.ts |
| 新增API | NA | 类名：WebAttribute； API声明：onMonitoredBlankScreen(callback: OnMonitorBlankScreenCallback): WebAttribute; 差异内容：onMonitoredBlankScreen(callback: OnMonitorBlankScreenCallback): WebAttribute; | component/web.d.ts |
| 新增API | NA | 类名：WebAttribute； API声明：enableBlankScreenMonitor(enable: boolean): WebAttribute; 差异内容：enableBlankScreenMonitor(enable: boolean): WebAttribute; | component/web.d.ts |
| 类新增同名方法且参数类型与已有的参数类型范围是包含关系 | 类名：WebResourceHandler； API声明：didFail(code: WebNetErrorList, completeIfNoResponse: boolean): void; 差异内容：didFail(code: WebNetErrorList, completeIfNoResponse: boolean): void; | 类名：WebResourceHandler； API声明：didFail(code: WebNetErrorList, completeIfNoResponse: boolean, customErrorCode: number): void; 差异内容：didFail(code: WebNetErrorList, completeIfNoResponse: boolean, customErrorCode: number): void; | api/@ohos.web.webview.d.ts |
