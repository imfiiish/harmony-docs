---
title: "IPC Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-ipckit-6101
fileName: js-apidiff-ipckit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# IPC Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: MessageSequence; API declaration: writeRemoteObject(object: IRemoteObject): void; Difference: object: IRemoteObject | Class Name: MessageSequence; API declaration: writeRemoteObject(obj: IRemoteObject): void; Difference: obj: IRemoteObject | api/@ohos.rpc.d.ts |
| Function changed | Class Name: MessageOption; API declaration: setAsync(async: boolean): void; Difference: async: boolean | Class Name: MessageOption; API declaration: setAsync(isAsync: boolean): void; Difference: isAsync: boolean | api/@ohos.rpc.d.ts |
| API added | NA | Class Name: rpc; API declaration: class CallingInfo Difference: class CallingInfo | api/@ohos.rpc.d.ts |
| API added | NA | Class Name: CallingInfo; API declaration: readonly callerPid: number; Difference: readonly callerPid: number; | api/@ohos.rpc.d.ts |
| API added | NA | Class Name: CallingInfo; API declaration: readonly callerUid: number; Difference: readonly callerUid: number; | api/@ohos.rpc.d.ts |
| API added | NA | Class Name: CallingInfo; API declaration: readonly callerTokenId: number; Difference: readonly callerTokenId: number; | api/@ohos.rpc.d.ts |
| API added | NA | Class Name: CallingInfo; API declaration: readonly remoteDeviceId: string; Difference: readonly remoteDeviceId: string; | api/@ohos.rpc.d.ts |
| API added | NA | Class Name: CallingInfo; API declaration: readonly localDeviceId: string; Difference: readonly localDeviceId: string; | api/@ohos.rpc.d.ts |
| API added | NA | Class Name: CallingInfo; API declaration: readonly isLocalCalling: boolean; Difference: readonly isLocalCalling: boolean; | api/@ohos.rpc.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: RemoteObject; API declaration: onRemoteMessageRequest(code: number, data: MessageSequence, reply: MessageSequence, options: MessageOption): boolean \| Promise<boolean>; Difference: onRemoteMessageRequest(code: number, data: MessageSequence, reply: MessageSequence, options: MessageOption): boolean \| Promise<boolean>; | Class Name: RemoteObject; API declaration: onRemoteMessageRequest(code: number, data: MessageSequence, reply: MessageSequence, options: MessageOption, callingInfo?: CallingInfo): boolean \| Promise<boolean>; Difference: onRemoteMessageRequest(code: number, data: MessageSequence, reply: MessageSequence, options: MessageOption, callingInfo?: CallingInfo): boolean \| Promise<boolean>; | api/@ohos.rpc.d.ts |
