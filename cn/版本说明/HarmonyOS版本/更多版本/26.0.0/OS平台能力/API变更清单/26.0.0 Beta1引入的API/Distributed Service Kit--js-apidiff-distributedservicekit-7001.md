---
title: "Distributed Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-distributedservicekit-7001
fileName: js-apidiff-distributedservicekit-7001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# Distributed Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：linkEnhance； API声明：function createServer(name: string): Server; 差异内容：NA | 类名：linkEnhance； API声明：function createServer(name: string): Server; 差异内容：801 | api/@ohos.distributedsched.linkEnhance.d.ts |
| 新增错误码 | 类名：linkEnhance； API声明：function createConnection(deviceId: string, name: string): Connection; 差异内容：NA | 类名：linkEnhance； API声明：function createConnection(deviceId: string, name: string): Connection; 差异内容：801 | api/@ohos.distributedsched.linkEnhance.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; 差异内容：NA | 类名：proxyChannelManager； API声明：function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function closeProxyChannel(channelId: number): void; 差异内容：NA | 类名：proxyChannelManager； API声明：function closeProxyChannel(channelId: number): void; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function sendData(channelId: number, data: ArrayBuffer): Promise<void>; 差异内容：NA | 类名：proxyChannelManager； API声明：function sendData(channelId: number, data: ArrayBuffer): Promise<void>; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
