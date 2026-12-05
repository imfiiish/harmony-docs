---
title: "Distributed Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-distributedservicekit-6111
fileName: js-apidiff-distributedservicekit-6111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.1(24) > OS平台能力 > API变更清单 > 6.1.1(24) Beta1引入的API"
updated: "2026-11-30 09:44:19"
---
# Distributed Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：proxyChannelManager； API声明：function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; 差异内容：NA | 类名：proxyChannelManager； API声明：function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function closeProxyChannel(channelId: number): void; 差异内容：NA | 类名：proxyChannelManager； API声明：function closeProxyChannel(channelId: number): void; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function sendData(channelId: number, data: ArrayBuffer): Promise<void>; 差异内容：NA | 类名：proxyChannelManager； API声明：function sendData(channelId: number, data: ArrayBuffer): Promise<void>; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function on(type: 'receiveData', channelId: number, callback: Callback<DataInfo>): void; 差异内容：NA | 类名：proxyChannelManager； API声明：function on(type: 'receiveData', channelId: number, callback: Callback<DataInfo>): void; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function off(type: 'receiveData', channelId: number, callback?: Callback<DataInfo>): void; 差异内容：NA | 类名：proxyChannelManager； API声明：function off(type: 'receiveData', channelId: number, callback?: Callback<DataInfo>): void; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function on(type: 'channelStateChange', channelId: number, callback: Callback<ChannelStateInfo>): void; 差异内容：NA | 类名：proxyChannelManager； API声明：function on(type: 'channelStateChange', channelId: number, callback: Callback<ChannelStateInfo>): void; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| 新增错误码 | 类名：proxyChannelManager； API声明：function off(type: 'channelStateChange', channelId: number, callback?: Callback<ChannelStateInfo>): void; 差异内容：NA | 类名：proxyChannelManager； API声明：function off(type: 'channelStateChange', channelId: number, callback?: Callback<ChannelStateInfo>): void; 差异内容：801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
