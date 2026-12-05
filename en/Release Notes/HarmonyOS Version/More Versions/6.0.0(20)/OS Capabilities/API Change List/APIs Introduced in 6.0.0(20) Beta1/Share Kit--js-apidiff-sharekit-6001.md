---
title: "Share Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-sharekit-6001
fileName: js-apidiff-sharekit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:13"
---
# Share Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: harmonyShare; API declaration: function on(event: 'knockShare', capability: SendCapabilityRegistry, callback: Callback<SharableTarget>): void; Difference: function on(event: 'knockShare', capability: SendCapabilityRegistry, callback: Callback<SharableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: function off(event: 'knockShare', capability: SendCapabilityRegistry, callback?: Callback<SharableTarget>): void; Difference: function off(event: 'knockShare', capability: SendCapabilityRegistry, callback?: Callback<SharableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: enum ShareResultCode Difference: enum ShareResultCode | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: ShareResultCode; API declaration: SHARE_SUCCESS = 0 Difference: SHARE_SUCCESS = 0 | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: ShareResultCode; API declaration: SEND_FAILED = 1 Difference: SEND_FAILED = 1 | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: ShareResultCode; API declaration: CANCEL_BY_SENDER = 2 Difference: CANCEL_BY_SENDER = 2 | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: ShareResultCode; API declaration: CANCEL_BY_RECEIVER = 3 Difference: CANCEL_BY_RECEIVER = 3 | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: interface TransferBaseResults Difference: interface TransferBaseResults | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: TransferBaseResults; API declaration: onResult?: Callback<ShareResultCode>; Difference: onResult?: Callback<ShareResultCode>; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: interface ReceiveCallback Difference: interface ReceiveCallback | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: ReceiveCallback; API declaration: onDataReceived: Callback<systemShare.SharedData>; Difference: onDataReceived: Callback<systemShare.SharedData>; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: interface BaseCapabilityRegistry Difference: interface BaseCapabilityRegistry | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: BaseCapabilityRegistry; API declaration: windowId: number; Difference: windowId: number; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: interface RecvCapabilityRegistry Difference: interface RecvCapabilityRegistry | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: interface SendCapabilityRegistry Difference: interface SendCapabilityRegistry | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: interface ReceivableTarget Difference: interface ReceivableTarget | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: ReceivableTarget; API declaration: receive(receiveUri: string, callback: ReceiveCallback): Promise<void>; Difference: receive(receiveUri: string, callback: ReceiveCallback): Promise<void>; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: function on(event: 'dataReceive', capability: RecvCapabilityRegistry, callback: Callback<ReceivableTarget>): void; Difference: function on(event: 'dataReceive', capability: RecvCapabilityRegistry, callback: Callback<ReceivableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: function off(event: 'dataReceive', capability: RecvCapabilityRegistry, callback?: Callback<ReceivableTarget>): void; Difference: function off(event: 'dataReceive', capability: RecvCapabilityRegistry, callback?: Callback<ReceivableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
