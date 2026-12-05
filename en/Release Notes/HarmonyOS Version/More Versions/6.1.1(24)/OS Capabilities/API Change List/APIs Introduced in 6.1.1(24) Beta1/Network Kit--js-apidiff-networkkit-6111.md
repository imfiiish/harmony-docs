---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-6111
fileName: js-apidiff-networkkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: WebSocketServer; API declaration: start(config: WebSocketServerConfig): Promise<boolean>; Difference: NA | Class Name: WebSocketServer; API declaration: start(config: WebSocketServerConfig): Promise<boolean>; Difference: 2302007 | api/@ohos.net.webSocket.d.ts |
| Property changed | Class Name: TLSSecureOptions; API declaration: cert?: string; Difference: string | Class Name: TLSSecureOptions; API declaration: cert?: string \| Array<string>; Difference: string,Array<string> | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: connection; API declaration: function getSystemNetPortStates(): Promise<NetPortStatesInfo>; Difference: function getSystemNetPortStates(): Promise<NetPortStatesInfo>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export interface NetPortStatesInfo Difference: export interface NetPortStatesInfo | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: NetPortStatesInfo; API declaration: tcpPortStatesInfo?: Array<TcpNetPortStatesInfo>; Difference: tcpPortStatesInfo?: Array<TcpNetPortStatesInfo>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: NetPortStatesInfo; API declaration: udpPortStatesInfo?: Array<UdpNetPortStatesInfo>; Difference: udpPortStatesInfo?: Array<UdpNetPortStatesInfo>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export interface TcpNetPortStatesInfo Difference: export interface TcpNetPortStatesInfo | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpNetPortStatesInfo; API declaration: tcpLocalIp: string; Difference: tcpLocalIp: string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpNetPortStatesInfo; API declaration: tcpLocalPort: number; Difference: tcpLocalPort: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpNetPortStatesInfo; API declaration: tcpRemoteIp: string; Difference: tcpRemoteIp: string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpNetPortStatesInfo; API declaration: tcpRemotePort: number; Difference: tcpRemotePort: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpNetPortStatesInfo; API declaration: tcpUid: number; Difference: tcpUid: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpNetPortStatesInfo; API declaration: tcpPid: number; Difference: tcpPid: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpNetPortStatesInfo; API declaration: tcpState: TcpState; Difference: tcpState: TcpState; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export interface UdpNetPortStatesInfo Difference: export interface UdpNetPortStatesInfo | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: UdpNetPortStatesInfo; API declaration: udpLocalIp: string; Difference: udpLocalIp: string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: UdpNetPortStatesInfo; API declaration: udpLocalPort: number; Difference: udpLocalPort: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: UdpNetPortStatesInfo; API declaration: udpUid: number; Difference: udpUid: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: UdpNetPortStatesInfo; API declaration: udpPid: number; Difference: udpPid: number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export enum TcpState Difference: export enum TcpState | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_ESTABLISHED = 1 Difference: TCP_ESTABLISHED = 1 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_SYN_SENT = 2 Difference: TCP_SYN_SENT = 2 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_SYN_RECV = 3 Difference: TCP_SYN_RECV = 3 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_FIN_WAIT1 = 4 Difference: TCP_FIN_WAIT1 = 4 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_FIN_WAIT2 = 5 Difference: TCP_FIN_WAIT2 = 5 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_TIME_WAIT = 6 Difference: TCP_TIME_WAIT = 6 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_CLOSE = 7 Difference: TCP_CLOSE = 7 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_CLOSE_WAIT = 8 Difference: TCP_CLOSE_WAIT = 8 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_LAST_ACK = 9 Difference: TCP_LAST_ACK = 9 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_LISTEN = 10 Difference: TCP_LISTEN = 10 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TcpState; API declaration: TCP_CLOSING = 11 Difference: TCP_CLOSING = 11 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: ConnectionProperties; API declaration: isIPv4LinkValid?: boolean; Difference: isIPv4LinkValid?: boolean; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: ConnectionProperties; API declaration: isIPv6LinkValid?: boolean; Difference: isIPv6LinkValid?: boolean; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: TCPExtraOptions; API declaration: tcpFastOpen?: boolean; Difference: tcpFastOpen?: boolean; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: HttpResponse; API declaration: connectionExtraInfo?: ConnectionExtraInfo; Difference: connectionExtraInfo?: ConnectionExtraInfo; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: http; API declaration: export interface ConnectionExtraInfo Difference: export interface ConnectionExtraInfo | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: networkProtocolName: string; Difference: networkProtocolName: string; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: tlsVersion?: TlsVersion; Difference: tlsVersion?: TlsVersion; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: cipherSuite?: CipherSuite; Difference: cipherSuite?: CipherSuite; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: localAddress: string; Difference: localAddress: string; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: remoteAddress: string; Difference: remoteAddress: string; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: localPort: number; Difference: localPort: number; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: remotePort: number; Difference: remotePort: number; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: isReusedConnection: boolean; Difference: isReusedConnection: boolean; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: isProxyConnection: boolean; Difference: isProxyConnection: boolean; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: isCacheHit: boolean; Difference: isCacheHit: boolean; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: ConnectionExtraInfo; API declaration: redirectCount: number; Difference: redirectCount: number; | api/@ohos.net.http.d.ts |
