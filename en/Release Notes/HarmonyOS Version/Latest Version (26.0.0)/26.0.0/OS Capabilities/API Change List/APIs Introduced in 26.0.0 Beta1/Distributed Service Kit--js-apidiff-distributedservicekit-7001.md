---
title: "Distributed Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-distributedservicekit-7001
fileName: js-apidiff-distributedservicekit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Distributed Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：linkEnhance； API declaration：function createServer(name: string): Server; Difference：NA | Class Name：linkEnhance； API declaration：function createServer(name: string): Server; Difference：801 | api/@ohos.distributedsched.linkEnhance.d.ts |
| Error code added | Class Name：linkEnhance； API declaration：function createConnection(deviceId: string, name: string): Connection; Difference：NA | Class Name：linkEnhance； API declaration：function createConnection(deviceId: string, name: string): Connection; Difference：801 | api/@ohos.distributedsched.linkEnhance.d.ts |
| Error code added | Class Name：proxyChannelManager； API declaration：function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; Difference：NA | Class Name：proxyChannelManager； API declaration：function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; Difference：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name：proxyChannelManager； API declaration：function closeProxyChannel(channelId: number): void; Difference：NA | Class Name：proxyChannelManager； API declaration：function closeProxyChannel(channelId: number): void; Difference：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name：proxyChannelManager； API declaration：function sendData(channelId: number, data: ArrayBuffer): Promise<void>; Difference：NA | Class Name：proxyChannelManager； API declaration：function sendData(channelId: number, data: ArrayBuffer): Promise<void>; Difference：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
