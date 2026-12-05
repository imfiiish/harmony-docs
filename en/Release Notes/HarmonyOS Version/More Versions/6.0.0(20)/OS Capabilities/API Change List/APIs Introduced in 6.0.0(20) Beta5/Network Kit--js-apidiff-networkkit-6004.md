---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-6004
fileName: js-apidiff-networkkit-6004
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta5"
updated: "2026-09-14 03:12:11"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: connection; API declaration: function setPacFileUrl(pacFileUrl: string): void; Difference: function setPacFileUrl(pacFileUrl: string): void; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function getPacFileUrl(): string; Difference: function getPacFileUrl(): string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function findProxyForUrl(url: string): string; Difference: function findProxyForUrl(url: string): string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: http; API declaration: export type SslType = 'TLS' \| 'TLCP'; Difference: export type SslType = 'TLS' \| 'TLCP'; | api/@ohos.net.http.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: VpnConnection; API declaration: generateVpnId(): Promise<string>; Difference: generateVpnId(): Promise<string>; | api/@ohos.net.vpnExtension.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: VpnConfig; API declaration: vpnId?: string; Difference: vpnId?: string; | api/@ohos.net.vpnExtension.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HttpRequestOptions; API declaration: sslType?: SslType; Difference: sslType?: SslType; | api/@ohos.net.http.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HttpRequestOptions; API declaration: clientEncCert?: ClientCert; Difference: clientEncCert?: ClientCert; | api/@ohos.net.http.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: VpnConnection; API declaration: destroy(): Promise<void>; Difference: destroy(): Promise<void>; | Class Name: VpnConnection; API declaration: destroy(vpnId: string): Promise<void>; Difference: destroy(vpnId: string): Promise<void>; | api/@ohos.net.vpnExtension.d.ts |
