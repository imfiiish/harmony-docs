---
title: "IPC Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-ipckit-510
fileName: js-apidiff-ipckit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# IPC Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: MessageSequence; API declaration: setSize(size: number): void; Difference: NA | Class Name: MessageSequence; API declaration: setSize(size: number): void; Difference: 1900009 | api/@ohos.rpc.d.ts |
| Error code added | Class Name: MessageSequence; API declaration: setCapacity(size: number): void; Difference: NA | Class Name: MessageSequence; API declaration: setCapacity(size: number): void; Difference: 1900009 | api/@ohos.rpc.d.ts |
| Error code added | Class Name: MessageSequence; API declaration: rewindRead(pos: number): void; Difference: NA | Class Name: MessageSequence; API declaration: rewindRead(pos: number): void; Difference: 1900010 | api/@ohos.rpc.d.ts |
| Error code added | Class Name: MessageSequence; API declaration: rewindWrite(pos: number): void; Difference: NA | Class Name: MessageSequence; API declaration: rewindWrite(pos: number): void; Difference: 1900009 | api/@ohos.rpc.d.ts |
| Error code added | Class Name: MessageSequence; API declaration: readAshmem(): Ashmem; Difference: NA | Class Name: MessageSequence; API declaration: readAshmem(): Ashmem; Difference: 1900010 | api/@ohos.rpc.d.ts |
| Error code added | Class Name: IRemoteObject; API declaration: registerDeathRecipient(recipient: DeathRecipient, flags: number): void; Difference: NA | Class Name: IRemoteObject; API declaration: registerDeathRecipient(recipient: DeathRecipient, flags: number): void; Difference: 1900005 | api/@ohos.rpc.d.ts |
| Error code added | Class Name: IRemoteObject; API declaration: unregisterDeathRecipient(recipient: DeathRecipient, flags: number): void; Difference: NA | Class Name: IRemoteObject; API declaration: unregisterDeathRecipient(recipient: DeathRecipient, flags: number): void; Difference: 1900005 | api/@ohos.rpc.d.ts |
| Error code deleted | Class Name: MessageSequence; API declaration: readByteArray(): number[]; Difference: 401 | Class Name: MessageSequence; API declaration: readByteArray(): number[]; Difference: NA | api/@ohos.rpc.d.ts |
| Error code deleted | Class Name: MessageSequence; API declaration: readAshmem(): Ashmem; Difference: 1900004,401 | Class Name: MessageSequence; API declaration: readAshmem(): Ashmem; Difference: NA | api/@ohos.rpc.d.ts |
| Error code changed | Class Name: MessageSequence; API declaration: writeAshmem(ashmem: Ashmem): void; Difference: 1900003,401 | Class Name: MessageSequence; API declaration: writeAshmem(ashmem: Ashmem): void; Difference: 1900009,401 | api/@ohos.rpc.d.ts |
