---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-6003
fileName: js-apidiff-networkkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: LocalSocketServer; API declaration: close(): Promise<void>; Difference: close(): Promise<void>; | api/@ohos.net.socket.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: TCPSocketServer; API declaration: close(): Promise<void>; Difference: close(): Promise<void>; | api/@ohos.net.socket.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: TLSSocketServer; API declaration: close(): Promise<void>; Difference: close(): Promise<void>; | api/@ohos.net.socket.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: RouteInfo; API declaration: isExcludedRoute?: boolean; Difference: isExcludedRoute?: boolean; | api/@ohos.net.connection.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HttpRequestOptions; API declaration: caData?: string; Difference: caData?: string; | api/@ohos.net.http.d.ts |
