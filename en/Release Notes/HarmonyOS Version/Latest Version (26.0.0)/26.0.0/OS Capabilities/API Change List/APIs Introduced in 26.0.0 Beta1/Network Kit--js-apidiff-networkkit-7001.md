---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-7001
fileName: js-apidiff-networkkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：connection； API declaration：function queryTraceRoute(destination: string, option?: TraceRouteOptions): Promise<TraceRouteInfo[]>; Difference：function queryTraceRoute(destination: string, option?: TraceRouteOptions): Promise<TraceRouteInfo[]>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：function queryProbeResult(destination: string, duration: number): Promise<ProbeResultInfo>; Difference：function queryProbeResult(destination: string, duration: number): Promise<ProbeResultInfo>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：export enum Socks5DnsStrategy Difference：export enum Socks5DnsStrategy | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5DnsStrategy； API declaration：SYSTEM_MODE = 0 Difference：SYSTEM_MODE = 0 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5DnsStrategy； API declaration：PROXY_MODE = 1 Difference：PROXY_MODE = 1 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：export interface Socks5Proxy Difference：export interface Socks5Proxy | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5Proxy； API declaration：host: string; Difference：host: string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5Proxy； API declaration：port: number; Difference：port: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5Proxy； API declaration：username?: string; Difference：username?: string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5Proxy； API declaration：password?: string; Difference：password?: string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5Proxy； API declaration：dnsStrategy?: Socks5DnsStrategy; Difference：dnsStrategy?: Socks5DnsStrategy; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：Socks5Proxy； API declaration：exclusionList?: Array<string>; Difference：exclusionList?: Array<string>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：export enum PacketsType Difference：export enum PacketsType | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：PacketsType； API declaration：NETCONN_PACKETS_ICMP = 0 Difference：NETCONN_PACKETS_ICMP = 0 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：PacketsType； API declaration：NETCONN_PACKETS_UDP = 1 Difference：NETCONN_PACKETS_UDP = 1 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：export interface TraceRouteOptions Difference：export interface TraceRouteOptions | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：TraceRouteOptions； API declaration：maxJumpNumber?: number; Difference：maxJumpNumber?: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：TraceRouteOptions； API declaration：packetsType?: PacketsType; Difference：packetsType?: PacketsType; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：export interface TraceRouteInfo Difference：export interface TraceRouteInfo | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：TraceRouteInfo； API declaration：jumpNo: number; Difference：jumpNo: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：TraceRouteInfo； API declaration：address: string; Difference：address: string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：TraceRouteInfo； API declaration：rtt: number[]; Difference：rtt: number[]; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：export interface ProbeResultInfo Difference：export interface ProbeResultInfo | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：ProbeResultInfo； API declaration：lossRate: number; Difference：lossRate: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：ProbeResultInfo； API declaration：rtt: number[]; Difference：rtt: number[]; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name：http； API declaration：type Socks5Proxy = connection.Socks5Proxy; Difference：type Socks5Proxy = connection.Socks5Proxy; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：http； API declaration：export type QueryParamValue = string \| number \| boolean \| null \| undefined; Difference：export type QueryParamValue = string \| number \| boolean \| null \| undefined; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：http； API declaration：export type QueryParamObject = Record<string, QueryParamValue \| QueryParamValue[]>; Difference：export type QueryParamObject = Record<string, QueryParamValue \| QueryParamValue[]>; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequestOptions； API declaration：body?: string \| Object \| ArrayBuffer; Difference：body?: string \| Object \| ArrayBuffer; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequestOptions； API declaration：queryParams?: string \| QueryParamObject; Difference：queryParams?: string \| QueryParamObject; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequestOptions； API declaration：enablePartialChain?: boolean; Difference：enablePartialChain?: boolean; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequestOptions； API declaration：reuseConnections?: boolean; Difference：reuseConnections?: boolean; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequestOptions； API declaration：inactivityMs?: number; Difference：inactivityMs?: number; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequestOptions； API declaration：usingSocks5Proxy?: Socks5Proxy; Difference：usingSocks5Proxy?: Socks5Proxy; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequest； API declaration：requestSync(url: string, options?: HttpRequestOptions): HttpResponse; Difference：requestSync(url: string, options?: HttpRequestOptions): HttpResponse; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：HttpRequest； API declaration：enableAutoCookie(enable: boolean): void; Difference：enableAutoCookie(enable: boolean): void; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：RequestMethod； API declaration：PATCH = "PATCH" Difference：PATCH = "PATCH" | api/@ohos.net.http.d.ts |
| API added | NA | Class Name：policy； API declaration：function getNetAccessPolicy(): Promise<NetAccessPolicy>; Difference：function getNetAccessPolicy(): Promise<NetAccessPolicy>; | api/@ohos.net.policy.d.ts |
| API added | NA | Class Name：policy； API declaration：export interface NetAccessPolicy Difference：export interface NetAccessPolicy | api/@ohos.net.policy.d.ts |
| API added | NA | Class Name：NetAccessPolicy； API declaration：allowWiFi: boolean; Difference：allowWiFi: boolean; | api/@ohos.net.policy.d.ts |
| API added | NA | Class Name：NetAccessPolicy； API declaration：allowCellular: boolean; Difference：allowCellular: boolean; | api/@ohos.net.policy.d.ts |
| API added | NA | Class Name：MulticastSocket； API declaration：setReuseAddress(reuse: boolean): void; Difference：setReuseAddress(reuse: boolean): void; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name：vpnExtension； API declaration：function createVpnObserver(): VpnObserver; Difference：function createVpnObserver(): VpnObserver; | api/@ohos.net.vpnExtension.d.ts |
| API added | NA | Class Name：vpnExtension； API declaration：export interface VpnObserver Difference：export interface VpnObserver | api/@ohos.net.vpnExtension.d.ts |
| API added | NA | Class Name：VpnObserver； API declaration：onAuthorizationResult(callback: Callback<boolean>): void; Difference：onAuthorizationResult(callback: Callback<boolean>): void; | api/@ohos.net.vpnExtension.d.ts |
| API added | NA | Class Name：VpnObserver； API declaration：offAuthorizationResult(callback?: Callback<boolean>): void; Difference：offAuthorizationResult(callback?: Callback<boolean>): void; | api/@ohos.net.vpnExtension.d.ts |
| API added | NA | Class Name：WebSocketRequestOptions； API declaration：minSupportTlsProtocol?: TlsProtocol; Difference：minSupportTlsProtocol?: TlsProtocol; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：webSocket； API declaration：export enum TlsProtocol Difference：export enum TlsProtocol | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：TlsProtocol； API declaration：TLS_V_1_0 = 0 Difference：TLS_V_1_0 = 0 | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：TlsProtocol； API declaration：TLS_V_1_1 = 1 Difference：TLS_V_1_1 = 1 | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：TlsProtocol； API declaration：TLS_V_1_2 = 2 Difference：TLS_V_1_2 = 2 | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：TlsProtocol； API declaration：TLS_V_1_3 = 3 Difference：TLS_V_1_3 = 3 | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：webSocket； API declaration：export interface WebSocketOpenInfo Difference：export interface WebSocketOpenInfo | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：WebSocketOpenInfo； API declaration：status: number; Difference：status: number; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：WebSocketOpenInfo； API declaration：message: string; Difference：message: string; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：WebSocketOpenInfo； API declaration：protocol?: string; Difference：protocol?: string; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：WebSocket； API declaration：on(type: 'openInfo', callback: AsyncCallback<WebSocketOpenInfo>): void; Difference：on(type: 'openInfo', callback: AsyncCallback<WebSocketOpenInfo>): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name：WebSocket； API declaration：off(type: 'openInfo', callback?: AsyncCallback<WebSocketOpenInfo>): void; Difference：off(type: 'openInfo', callback?: AsyncCallback<WebSocketOpenInfo>): void; | api/@ohos.net.webSocket.d.ts |
