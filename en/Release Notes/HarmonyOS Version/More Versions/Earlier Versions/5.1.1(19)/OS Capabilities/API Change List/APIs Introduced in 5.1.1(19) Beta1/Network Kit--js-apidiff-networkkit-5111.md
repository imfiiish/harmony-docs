---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-5111
fileName: js-apidiff-networkkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: webSocket; API declaration: function createWebSocketServer(): WebSocketServer; Difference: function createWebSocketServer(): WebSocketServer; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: webSocket; API declaration: export interface WebSocketServerConfig Difference: export interface WebSocketServerConfig | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServerConfig; API declaration: serverIP?: string; Difference: serverIP?: string; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServerConfig; API declaration: serverPort: number; Difference: serverPort: number; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServerConfig; API declaration: serverCert?: ServerCert; Difference: serverCert?: ServerCert; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServerConfig; API declaration: maxConcurrentClientsNumber: number; Difference: maxConcurrentClientsNumber: number; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServerConfig; API declaration: protocol?: string; Difference: protocol?: string; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServerConfig; API declaration: maxConnectionsForOneClient: number; Difference: maxConnectionsForOneClient: number; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: webSocket; API declaration: export interface ServerCert Difference: export interface ServerCert | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: ServerCert; API declaration: certPath: string; Difference: certPath: string; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: ServerCert; API declaration: keyPath: string; Difference: keyPath: string; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: webSocket; API declaration: export interface WebSocketConnection Difference: export interface WebSocketConnection | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketConnection; API declaration: clientIP: string; Difference: clientIP: string; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketConnection; API declaration: clientPort: number; Difference: clientPort: number; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: webSocket; API declaration: export interface WebSocketMessage Difference: export interface WebSocketMessage | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketMessage; API declaration: data: string \| ArrayBuffer; Difference: data: string \| ArrayBuffer; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketMessage; API declaration: clientConnection: WebSocketConnection; Difference: clientConnection: WebSocketConnection; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: webSocket; API declaration: export type ClientConnectionCloseCallback = (clientConnection: WebSocketConnection, closeReason: CloseResult) => void; Difference: export type ClientConnectionCloseCallback = (clientConnection: WebSocketConnection, closeReason: CloseResult) => void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: webSocket; API declaration: export interface WebSocketServer Difference: export interface WebSocketServer | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: start(config: WebSocketServerConfig): Promise<boolean>; Difference: start(config: WebSocketServerConfig): Promise<boolean>; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: listAllConnections(): WebSocketConnection[]; Difference: listAllConnections(): WebSocketConnection[]; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: close(connection: WebSocketConnection, options?: webSocket.WebSocketCloseOptions): Promise<boolean>; Difference: close(connection: WebSocketConnection, options?: webSocket.WebSocketCloseOptions): Promise<boolean>; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: send(data: string \| ArrayBuffer, connection: WebSocketConnection): Promise<boolean>; Difference: send(data: string \| ArrayBuffer, connection: WebSocketConnection): Promise<boolean>; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: stop(): Promise<boolean>; Difference: stop(): Promise<boolean>; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: on(type: 'error', callback: ErrorCallback): void; Difference: on(type: 'error', callback: ErrorCallback): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: on(type: 'connect', callback: Callback<WebSocketConnection>): void; Difference: on(type: 'connect', callback: Callback<WebSocketConnection>): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: on(type: 'messageReceive', callback: Callback<WebSocketMessage>): void; Difference: on(type: 'messageReceive', callback: Callback<WebSocketMessage>): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: on(type: 'close', callback: ClientConnectionCloseCallback): void; Difference: on(type: 'close', callback: ClientConnectionCloseCallback): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: off(type: 'error', callback?: ErrorCallback): void; Difference: off(type: 'error', callback?: ErrorCallback): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: off(type: 'connect', callback?: Callback<WebSocketConnection>): void; Difference: off(type: 'connect', callback?: Callback<WebSocketConnection>): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: off(type: 'close', callback?: ClientConnectionCloseCallback): void; Difference: off(type: 'close', callback?: ClientConnectionCloseCallback): void; | api/@ohos.net.webSocket.d.ts |
| API added | NA | Class Name: WebSocketServer; API declaration: off(type: 'messageReceive', callback?: Callback<WebSocketMessage>): void; Difference: off(type: 'messageReceive', callback?: Callback<WebSocketMessage>): void; | api/@ohos.net.webSocket.d.ts |
