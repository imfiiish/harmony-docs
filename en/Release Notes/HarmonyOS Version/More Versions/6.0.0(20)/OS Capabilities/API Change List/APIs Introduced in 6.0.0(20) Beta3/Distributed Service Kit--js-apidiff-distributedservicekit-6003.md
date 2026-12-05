---
title: "Distributed Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-distributedservicekit-6003
fileName: js-apidiff-distributedservicekit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Distributed Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace proxyChannelManager Difference: declare namespace proxyChannelManager | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; Difference: function openProxyChannel(channelInfo: ChannelInfo): Promise<number>; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: function closeProxyChannel(channelId: number): void; Difference: function closeProxyChannel(channelId: number): void; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: function sendData(channelId: number, data: ArrayBuffer): Promise<void>; Difference: function sendData(channelId: number, data: ArrayBuffer): Promise<void>; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: function on(type: 'receiveData', channelId: number, callback: Callback<DataInfo>): void; Difference: function on(type: 'receiveData', channelId: number, callback: Callback<DataInfo>): void; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: function off(type: 'receiveData', channelId: number, callback?: Callback<DataInfo>): void; Difference: function off(type: 'receiveData', channelId: number, callback?: Callback<DataInfo>): void; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: function on(type: 'channelStateChange', channelId: number, callback: Callback<ChannelStateInfo>): void; Difference: function on(type: 'channelStateChange', channelId: number, callback: Callback<ChannelStateInfo>): void; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: function off(type: 'channelStateChange', channelId: number, callback?: Callback<ChannelStateInfo>): void; Difference: function off(type: 'channelStateChange', channelId: number, callback?: Callback<ChannelStateInfo>): void; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: interface DataInfo Difference: interface DataInfo | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: DataInfo; API declaration: channelId: number; Difference: channelId: number; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: DataInfo; API declaration: data: ArrayBuffer; Difference: data: ArrayBuffer; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: enum LinkType Difference: enum LinkType | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: LinkType; API declaration: LINK_BR = 0 Difference: LINK_BR = 0 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: interface ChannelInfo Difference: interface ChannelInfo | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelInfo; API declaration: linkType: LinkType; Difference: linkType: LinkType; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelInfo; API declaration: peerDevAddr: string; Difference: peerDevAddr: string; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelInfo; API declaration: peerUuid: string; Difference: peerUuid: string; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: enum ChannelState Difference: enum ChannelState | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelState; API declaration: CHANNEL_WAIT_RESUME = 0 Difference: CHANNEL_WAIT_RESUME = 0 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelState; API declaration: CHANNEL_RESUME = 1 Difference: CHANNEL_RESUME = 1 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelState; API declaration: CHANNEL_EXCEPTION_SOFTWARE_FAILED = 2 Difference: CHANNEL_EXCEPTION_SOFTWARE_FAILED = 2 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelState; API declaration: CHANNEL_BR_NO_PAIRED = 3 Difference: CHANNEL_BR_NO_PAIRED = 3 | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: proxyChannelManager; API declaration: interface ChannelStateInfo Difference: interface ChannelStateInfo | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelStateInfo; API declaration: channelId: number; Difference: channelId: number; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| API added | NA | Class Name: ChannelStateInfo; API declaration: state: ChannelState; Difference: state: ChannelState; | api/@ohos.distributedsched.proxyChannelManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.distributedsched.proxyChannelManager.d.ts Difference: DistributedServiceKit | api/@ohos.distributedsched.proxyChannelManager.d.ts |
