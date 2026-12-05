---
title: "Remote Communication Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-remotecommunicationkit-6001
fileName: js-apidiff-remotecommunicationkit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:13"
---
# Remote Communication Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Custom type changed | Class Name: rcp; API declaration: export type DebugEvent = 'text' \| 'headerIn' \| 'headerOut' \| 'dataIn' \| 'dataOut' \| 'sslDataIn' \| 'sslDataOut'; Difference: 'text' \| 'headerIn' \| 'headerOut' \| 'dataIn' \| 'dataOut' \| 'sslDataIn' \| 'sslDataOut' | Class Name: rcp; API declaration: export type DebugEvent = 'text' \| 'headerIn' \| 'headerOut' \| 'dataIn' \| 'dataOut' \| 'sslDataIn' \| 'sslDataOut' \| 'srcAddr' \| 'dstAddr'; Difference: 'text' \| 'headerIn' \| 'headerOut' \| 'dataIn' \| 'dataOut' \| 'sslDataIn' \| 'sslDataOut' \| 'srcAddr' \| 'dstAddr' | api/@hms.collaboration.rcp.d.ts |
| Custom type changed | Class Name: rcp; API declaration: export type OnDataReceive = (incomingData: ArrayBuffer) => number \| void \| Promise<void>; Difference: NA | Class Name: rcp; API declaration: export type OnDataReceive = (incomingData: ArrayBuffer, request?: Request) => number \| void \| Promise<void>; Difference: request?: Request | api/@hms.collaboration.rcp.d.ts |
| Custom type changed | Class Name: rcp; API declaration: export type OnUploadProgress = (totalSize: number, transferredSize: number) => void; Difference: NA | Class Name: rcp; API declaration: export type OnUploadProgress = (totalSize: number, transferredSize: number, request?: Request) => void; Difference: request?: Request | api/@hms.collaboration.rcp.d.ts |
| Custom type changed | Class Name: rcp; API declaration: export type OnDownloadProgress = (totalSize: number, transferredSize: number) => void; Difference: NA | Class Name: rcp; API declaration: export type OnDownloadProgress = (totalSize: number, transferredSize: number, request?: Request) => void; Difference: request?: Request | api/@hms.collaboration.rcp.d.ts |
| Custom type changed | Class Name: rcp; API declaration: export type OnHeaderReceive = (headers: ResponseHeaders) => void; Difference: NA | Class Name: rcp; API declaration: export type OnHeaderReceive = (headers: ResponseHeaders, request?: Request) => void; Difference: request?: Request | api/@hms.collaboration.rcp.d.ts |
| Custom type changed | Class Name: rcp; API declaration: export type OnDataEnd = () => void; Difference: NA | Class Name: rcp; API declaration: export type OnDataEnd = (request?: Request) => void; Difference: request?: Request | api/@hms.collaboration.rcp.d.ts |
| Custom type changed | Class Name: rcp; API declaration: export type OnCanceled = () => void; Difference: NA | Class Name: rcp; API declaration: export type OnCanceled = (request?: Request) => void; Difference: request?: Request | api/@hms.collaboration.rcp.d.ts |
| Custom type changed | Class Name: rcp; API declaration: export type OnTimeInfo = (timeInfo: TimeInfo) => void; Difference: NA | Class Name: rcp; API declaration: export type OnTimeInfo = (timeInfo: TimeInfo, request?: Request) => void; Difference: request?: Request | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface TcpConfiguration Difference: export interface TcpConfiguration | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TcpConfiguration; API declaration: keepIdleSec?: number; Difference: keepIdleSec?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TcpConfiguration; API declaration: userTimeoutMs?: number; Difference: userTimeoutMs?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TcpConfiguration; API declaration: keepCnt?: number; Difference: keepCnt?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TcpConfiguration; API declaration: keepIntervalSec?: number; Difference: keepIntervalSec?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export type OnStatusCodeReceive = (statusCode: number, request?: Request) => void; Difference: export type OnStatusCodeReceive = (statusCode: number, request?: Request) => void; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface TlsVersionRangeOptions Difference: export interface TlsVersionRangeOptions | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TlsVersionRangeOptions; API declaration: min?: TlsVersion; Difference: min?: TlsVersion; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TlsVersionRangeOptions; API declaration: max?: TlsVersion; Difference: max?: TlsVersion; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TlsVersionRangeOptions; API declaration: cipherSuite?: CipherSuite[]; Difference: cipherSuite?: CipherSuite[]; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export type TlsVersion = 'TlsV1.0' \| 'TlsV1.1' \| 'TlsV1.2' \| 'TlsV1.3'; Difference: export type TlsVersion = 'TlsV1.0' \| 'TlsV1.1' \| 'TlsV1.2' \| 'TlsV1.3'; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: InfoToCollect; API declaration: srcAddr?: boolean; Difference: srcAddr?: boolean; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: InfoToCollect; API declaration: dstAddr?: boolean; Difference: dstAddr?: boolean; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: TransferConfiguration; API declaration: tcp?: TcpConfiguration; Difference: tcp?: TcpConfiguration; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: DnsConfiguration; API declaration: happyEyeballOnDnsRule?: boolean; Difference: happyEyeballOnDnsRule?: boolean; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SecurityConfiguration; API declaration: tlsRange?: TlsVersionRangeOptions; Difference: tlsRange?: TlsVersionRangeOptions; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HttpEventsHandler; API declaration: onStatusCodeReceive?: OnStatusCodeReceive; Difference: onStatusCodeReceive?: OnStatusCodeReceive; | api/@hms.collaboration.rcp.d.ts |
