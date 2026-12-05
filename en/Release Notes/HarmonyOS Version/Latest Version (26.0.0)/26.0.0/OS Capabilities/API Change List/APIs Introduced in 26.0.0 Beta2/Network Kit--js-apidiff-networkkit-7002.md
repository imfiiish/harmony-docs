---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-7002
fileName: js-apidiff-networkkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：HttpRequest； API declaration：request(url: string, callback: AsyncCallback<HttpResponse>): void; Difference：NA | Class Name：HttpRequest； API declaration：request(url: string, callback: AsyncCallback<HttpResponse>): void; Difference：2300996 | api/@ohos.net.http.d.ts |
| Error code added | Class Name：HttpRequest； API declaration：request(url: string, options: HttpRequestOptions, callback: AsyncCallback<HttpResponse>): void; Difference：NA | Class Name：HttpRequest； API declaration：request(url: string, options: HttpRequestOptions, callback: AsyncCallback<HttpResponse>): void; Difference：2300996 | api/@ohos.net.http.d.ts |
| Error code added | Class Name：HttpRequest； API declaration：request(url: string, options?: HttpRequestOptions): Promise<HttpResponse>; Difference：NA | Class Name：HttpRequest； API declaration：request(url: string, options?: HttpRequestOptions): Promise<HttpResponse>; Difference：2300996 | api/@ohos.net.http.d.ts |
| Error code added | Class Name：HttpRequest； API declaration：requestSync(url: string, options?: HttpRequestOptions): HttpResponse; Difference：NA | Class Name：HttpRequest； API declaration：requestSync(url: string, options?: HttpRequestOptions): HttpResponse; Difference：2300996 | api/@ohos.net.http.d.ts |
| Error code added | Class Name：HttpRequest； API declaration：requestInStream(url: string, callback: AsyncCallback<number>): void; Difference：NA | Class Name：HttpRequest； API declaration：requestInStream(url: string, callback: AsyncCallback<number>): void; Difference：2300996 | api/@ohos.net.http.d.ts |
| Error code added | Class Name：HttpRequest； API declaration：requestInStream(url: string, options: HttpRequestOptions, callback: AsyncCallback<number>): void; Difference：NA | Class Name：HttpRequest； API declaration：requestInStream(url: string, options: HttpRequestOptions, callback: AsyncCallback<number>): void; Difference：2300996 | api/@ohos.net.http.d.ts |
| Error code added | Class Name：HttpRequest； API declaration：requestInStream(url: string, options?: HttpRequestOptions): Promise<number>; Difference：NA | Class Name：HttpRequest； API declaration：requestInStream(url: string, options?: HttpRequestOptions): Promise<number>; Difference：2300996 | api/@ohos.net.http.d.ts |
| Error code added | Class Name：statistics； API declaration：function getUidRxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：NA | Class Name：statistics； API declaration：function getUidRxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：201 | api/@ohos.net.statistics.d.ts |
| Error code added | Class Name：statistics； API declaration：function getUidRxBytes(uid: number): Promise<number>; Difference：NA | Class Name：statistics； API declaration：function getUidRxBytes(uid: number): Promise<number>; Difference：201 | api/@ohos.net.statistics.d.ts |
| Error code added | Class Name：statistics； API declaration：function getUidTxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：NA | Class Name：statistics； API declaration：function getUidTxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：201 | api/@ohos.net.statistics.d.ts |
| Error code added | Class Name：statistics； API declaration：function getUidTxBytes(uid: number): Promise<number>; Difference：NA | Class Name：statistics； API declaration：function getUidTxBytes(uid: number): Promise<number>; Difference：201 | api/@ohos.net.statistics.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidRxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：NA | Class Name：statistics； API declaration：function getUidRxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：ohos.permission.GET_NETWORK_STATS | api/@ohos.net.statistics.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidRxBytes(uid: number): Promise<number>; Difference：NA | Class Name：statistics； API declaration：function getUidRxBytes(uid: number): Promise<number>; Difference：ohos.permission.GET_NETWORK_STATS | api/@ohos.net.statistics.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidTxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：NA | Class Name：statistics； API declaration：function getUidTxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：ohos.permission.GET_NETWORK_STATS | api/@ohos.net.statistics.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidTxBytes(uid: number): Promise<number>; Difference：NA | Class Name：statistics； API declaration：function getUidTxBytes(uid: number): Promise<number>; Difference：ohos.permission.GET_NETWORK_STATS | api/@ohos.net.statistics.d.ts |
| API added | NA | Class Name：http； API declaration：export type X509Cert = cert.X509Cert; Difference：export type X509Cert = cert.X509Cert; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：http； API declaration：export interface ValidationContext Difference：export interface ValidationContext | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：ValidationContext； API declaration：pemCerts: string[]; Difference：pemCerts: string[]; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：ValidationContext； API declaration：x509Certs: X509Cert[]; Difference：x509Certs: X509Cert[]; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：ValidationContext； API declaration：host: string; Difference：host: string; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：ValidationContext； API declaration：ip: string; Difference：ip: string; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：http； API declaration：export type ValidationCallback = (context: ValidationContext) => boolean \| Promise<boolean>; Difference：export type ValidationCallback = (context: ValidationContext) => boolean \| Promise<boolean>; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：connection； API declaration：function refreshGlobalHttpProxy(): Promise<HttpProxy>; Difference：function refreshGlobalHttpProxy(): Promise<HttpProxy>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：NetFirewallRule； API declaration：interface?: string; Difference：interface?: string; | api/@ohos.net.netFirewall.d.ts |
| API added | NA | Class Name：networkSecurity； API declaration：export function verifyCertChain(cert: CertBlob[], caCert?: CertBlob, hostname?: string): Promise<CertBlob[]>; Difference：export function verifyCertChain(cert: CertBlob[], caCert?: CertBlob, hostname?: string): Promise<CertBlob[]>; | api/@ohos.net.networkSecurity.d.ts |
| API added | NA | Class Name：WebSocketRequestOptions； API declaration：supportOriginPort?: boolean; Difference：supportOriginPort?: boolean; | api/@ohos.net.webSocket.d.ts |
