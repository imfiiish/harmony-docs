---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-6101
fileName: js-apidiff-networkkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: connection; API declaration: function getAddressesByNameWithOptions(host: string, option?: QueryOptions): Promise<Array<NetAddress>>; Difference: function getAddressesByNameWithOptions(host: string, option?: QueryOptions): Promise<Array<NetAddress>>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function getConnectOwnerUid(protocol: ProtocolType, local: NetAddress, remote: NetAddress): Promise<number>; Difference: function getConnectOwnerUid(protocol: ProtocolType, local: NetAddress, remote: NetAddress): Promise<number>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function getConnectOwnerUidSync(protocol: ProtocolType, local: NetAddress, remote: NetAddress): number; Difference: function getConnectOwnerUidSync(protocol: ProtocolType, local: NetAddress, remote: NetAddress): number; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function getDnsAscii(host: string, flag?: ConversionProcess): string; Difference: function getDnsAscii(host: string, flag?: ConversionProcess): string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function getDnsUnicode(host: string, flag?: ConversionProcess): string; Difference: function getDnsUnicode(host: string, flag?: ConversionProcess): string; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export interface QueryOptions Difference: export interface QueryOptions | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: QueryOptions; API declaration: family?: FamilyType; Difference: family?: FamilyType; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export enum FamilyType Difference: export enum FamilyType | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: FamilyType; API declaration: FAMILY_TYPE_ALL = 0 Difference: FAMILY_TYPE_ALL = 0 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: FamilyType; API declaration: FAMILY_TYPE_IPV4 = 1 Difference: FAMILY_TYPE_IPV4 = 1 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: FamilyType; API declaration: FAMILY_TYPE_IPV6 = 2 Difference: FAMILY_TYPE_IPV6 = 2 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: NetHandle; API declaration: getAddressesByNameWithOptions(host: string, option?: QueryOptions): Promise<Array<NetAddress>>; Difference: getAddressesByNameWithOptions(host: string, option?: QueryOptions): Promise<Array<NetAddress>>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export enum ConversionProcess Difference: export enum ConversionProcess | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: ConversionProcess; API declaration: NO_CONFIGURATION = 0 Difference: NO_CONFIGURATION = 0 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: ConversionProcess; API declaration: ALLOW_UNASSIGNED = 1 Difference: ALLOW_UNASSIGNED = 1 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: ConversionProcess; API declaration: USE_STD3_ASCII_RULES = 2 Difference: USE_STD3_ASCII_RULES = 2 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: export enum ProtocolType Difference: export enum ProtocolType | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: ProtocolType; API declaration: PROTO_TYPE_TCP = 6 Difference: PROTO_TYPE_TCP = 6 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: ProtocolType; API declaration: PROTO_TYPE_UDP = 17 Difference: PROTO_TYPE_UDP = 17 | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: HttpRequestOptions; API declaration: customMethod?: string; Difference: customMethod?: string; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: HttpRequestOptions; API declaration: pathPreference?: PathPreference; Difference: pathPreference?: PathPreference; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: HttpRequestOptions; API declaration: maxRedirects?: number; Difference: maxRedirects?: number; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: HttpRequestOptions; API declaration: sniHostName?: string; Difference: sniHostName?: string; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: http; API declaration: export type PathPreference = 'auto' \| 'primaryCellular' \| 'secondaryCellular'; Difference: export type PathPreference = 'auto' \| 'primaryCellular' \| 'secondaryCellular'; | api/@ohos.net.http.d.ts |
| API added | NA | Class Name: UDPSocket; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: MulticastSocket; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: LocalSocketConnection; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: LocalSocketServer; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: TCPSocketConnection; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: TCPSocketServer; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: TLSSocketConnection; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
| API added | NA | Class Name: TLSSocketServer; API declaration: getSocketFd(): Promise<number>; Difference: getSocketFd(): Promise<number>; | api/@ohos.net.socket.d.ts |
