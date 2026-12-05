---
title: "IPC Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-ipckit-7003
fileName: js-apidiff-ipckit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:05"
---
# IPC Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API updated to support for atomic services | Class Name：global； API declaration：declare namespace rpc Difference：NA | Class Name：global； API declaration：declare namespace rpc Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：rpc； API declaration：class MessageSequence Difference：NA | Class Name：rpc； API declaration：class MessageSequence Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageSequence； API declaration：writeInt(val: number): void; Difference：NA | Class Name：MessageSequence； API declaration：writeInt(val: number): void; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageSequence； API declaration：writeString(val: string): void; Difference：NA | Class Name：MessageSequence； API declaration：writeString(val: string): void; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageSequence； API declaration：readInt(): number; Difference：NA | Class Name：MessageSequence； API declaration：readInt(): number; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageSequence； API declaration：readString(): string; Difference：NA | Class Name：MessageSequence； API declaration：readString(): string; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：rpc； API declaration：class MessageOption Difference：NA | Class Name：rpc； API declaration：class MessageOption Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：static readonly TF_SYNC: number; Difference：NA | Class Name：MessageOption； API declaration：static readonly TF_SYNC: number; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：static readonly TF_ASYNC: number; Difference：NA | Class Name：MessageOption； API declaration：static readonly TF_ASYNC: number; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：static readonly TF_ACCEPT_FDS: number; Difference：NA | Class Name：MessageOption； API declaration：static readonly TF_ACCEPT_FDS: number; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：static readonly TF_WAIT_TIME: number; Difference：NA | Class Name：MessageOption； API declaration：static readonly TF_WAIT_TIME: number; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：getFlags(): number; Difference：NA | Class Name：MessageOption； API declaration：getFlags(): number; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：setFlags(flags: number): void; Difference：NA | Class Name：MessageOption； API declaration：setFlags(flags: number): void; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：isAsync(): boolean; Difference：NA | Class Name：MessageOption； API declaration：isAsync(): boolean; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：setAsync(isAsync: boolean): void; Difference：NA | Class Name：MessageOption； API declaration：setAsync(isAsync: boolean): void; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：getWaitTime(): number; Difference：NA | Class Name：MessageOption； API declaration：getWaitTime(): number; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：MessageOption； API declaration：setWaitTime(waitTime: number): void; Difference：NA | Class Name：MessageOption； API declaration：setWaitTime(waitTime: number): void; Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：rpc； API declaration：class RemoteObject Difference：NA | Class Name：rpc； API declaration：class RemoteObject Difference：atomicservice | api/@ohos.rpc.d.ts |
| API updated to support for atomic services | Class Name：RemoteObject； API declaration：onRemoteMessageRequest(code: number, data: MessageSequence, reply: MessageSequence, options: MessageOption): boolean \| Promise<boolean>; Difference：NA | Class Name：RemoteObject； API declaration：onRemoteMessageRequest(code: number, data: MessageSequence, reply: MessageSequence, options: MessageOption): boolean \| Promise<boolean>; Difference：atomicservice | api/@ohos.rpc.d.ts |
