---
title: "Distributed Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-distributedservicekit-6001
fileName: js-apidiff-distributedservicekit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:12"
---
# Distributed Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace linkEnhance Difference: declare namespace linkEnhance | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: linkEnhance; API declaration: interface ConnectResult Difference: interface ConnectResult | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: ConnectResult; API declaration: deviceId: string; Difference: deviceId: string; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: ConnectResult; API declaration: success: boolean; Difference: success: boolean; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: ConnectResult; API declaration: reason: number; Difference: reason: number; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: linkEnhance; API declaration: interface Server Difference: interface Server | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Server; API declaration: start(): void; Difference: start(): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Server; API declaration: stop(): void; Difference: stop(): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Server; API declaration: close(): void; Difference: close(): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Server; API declaration: on(type: 'connectionAccepted', callback: Callback<Connection>): void; Difference: on(type: 'connectionAccepted', callback: Callback<Connection>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Server; API declaration: off(type: 'connectionAccepted', callback?: Callback<Connection>): void; Difference: off(type: 'connectionAccepted', callback?: Callback<Connection>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Server; API declaration: on(type: 'serverStopped', callback: Callback<number>): void; Difference: on(type: 'serverStopped', callback: Callback<number>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Server; API declaration: off(type: 'serverStopped', callback?: Callback<number>): void; Difference: off(type: 'serverStopped', callback?: Callback<number>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: linkEnhance; API declaration: function createServer(name: string): Server; Difference: function createServer(name: string): Server; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: linkEnhance; API declaration: interface Connection Difference: interface Connection | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: connect(): void; Difference: connect(): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: disconnect(): void; Difference: disconnect(): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: close(): void; Difference: close(): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: getPeerDeviceId(): string; Difference: getPeerDeviceId(): string; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: sendData(data: ArrayBuffer): void; Difference: sendData(data: ArrayBuffer): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: on(type: 'connectResult', callback: Callback<ConnectResult>): void; Difference: on(type: 'connectResult', callback: Callback<ConnectResult>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: off(type: 'connectResult', callback?: Callback<ConnectResult>): void; Difference: off(type: 'connectResult', callback?: Callback<ConnectResult>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: on(type: 'disconnected', callback: Callback<number>): void; Difference: on(type: 'disconnected', callback: Callback<number>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: off(type: 'disconnected', callback?: Callback<number>): void; Difference: off(type: 'disconnected', callback?: Callback<number>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: on(type: 'dataReceived', callback: Callback<ArrayBuffer>): void; Difference: on(type: 'dataReceived', callback: Callback<ArrayBuffer>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: Connection; API declaration: off(type: 'dataReceived', callback?: Callback<ArrayBuffer>): void; Difference: off(type: 'dataReceived', callback?: Callback<ArrayBuffer>): void; | api/@ohos.distributedsched.linkEnhance.d.ts |
| API added | NA | Class Name: linkEnhance; API declaration: function createConnection(deviceId: string, name: string): Connection; Difference: function createConnection(deviceId: string, name: string): Connection; | api/@ohos.distributedsched.linkEnhance.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.distributedsched.linkEnhance.d.ts Difference: DistributedServiceKit | api/@ohos.distributedsched.linkEnhance.d.ts |
