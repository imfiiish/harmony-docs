---
title: "Distributed Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-distributedservicekit-6111
fileName: js-apidiff-distributedservicekit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Distributed Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: proxyChannelManager; API declaration: function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; Difference: NA | Class Name: proxyChannelManager; API declaration: function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; Difference: 801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name: proxyChannelManager; API declaration: function closeProxyChannel(channelId: number): void; Difference: NA | Class Name: proxyChannelManager; API declaration: function closeProxyChannel(channelId: number): void; Difference: 801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name: proxyChannelManager; API declaration: function sendData(channelId: number, data: ArrayBuffer): Promise<void>; Difference: NA | Class Name: proxyChannelManager; API declaration: function sendData(channelId: number, data: ArrayBuffer): Promise<void>; Difference: 801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name: proxyChannelManager; API declaration: function on(type: 'receiveData', channelId: number, callback: Callback<DataInfo>): void; Difference: NA | Class Name: proxyChannelManager; API declaration: function on(type: 'receiveData', channelId: number, callback: Callback<DataInfo>): void; Difference: 801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name: proxyChannelManager; API declaration: function off(type: 'receiveData', channelId: number, callback?: Callback<DataInfo>): void; Difference: NA | Class Name: proxyChannelManager; API declaration: function off(type: 'receiveData', channelId: number, callback?: Callback<DataInfo>): void; Difference: 801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name: proxyChannelManager; API declaration: function on(type: 'channelStateChange', channelId: number, callback: Callback<ChannelStateInfo>): void; Difference: NA | Class Name: proxyChannelManager; API declaration: function on(type: 'channelStateChange', channelId: number, callback: Callback<ChannelStateInfo>): void; Difference: 801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Error code added | Class Name: proxyChannelManager; API declaration: function off(type: 'channelStateChange', channelId: number, callback?: Callback<ChannelStateInfo>): void; Difference: NA | Class Name: proxyChannelManager; API declaration: function off(type: 'channelStateChange', channelId: number, callback?: Callback<ChannelStateInfo>): void; Difference: 801 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
