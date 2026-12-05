---
title: "IPC Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-ipckit-510
fileName: js-apidiff-ipckit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:20"
---
# IPC Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：MessageSequence； API声明：setSize(size: number): void; 差异内容：NA | 类名：MessageSequence； API声明：setSize(size: number): void; 差异内容：1900009 | api/@ohos.rpc.d.ts |
| 新增错误码 | 类名：MessageSequence； API声明：setCapacity(size: number): void; 差异内容：NA | 类名：MessageSequence； API声明：setCapacity(size: number): void; 差异内容：1900009 | api/@ohos.rpc.d.ts |
| 新增错误码 | 类名：MessageSequence； API声明：rewindRead(pos: number): void; 差异内容：NA | 类名：MessageSequence； API声明：rewindRead(pos: number): void; 差异内容：1900010 | api/@ohos.rpc.d.ts |
| 新增错误码 | 类名：MessageSequence； API声明：rewindWrite(pos: number): void; 差异内容：NA | 类名：MessageSequence； API声明：rewindWrite(pos: number): void; 差异内容：1900009 | api/@ohos.rpc.d.ts |
| 新增错误码 | 类名：MessageSequence； API声明：readAshmem(): Ashmem; 差异内容：NA | 类名：MessageSequence； API声明：readAshmem(): Ashmem; 差异内容：1900010 | api/@ohos.rpc.d.ts |
| 新增错误码 | 类名：IRemoteObject； API声明：registerDeathRecipient(recipient: DeathRecipient, flags: number): void; 差异内容：NA | 类名：IRemoteObject； API声明：registerDeathRecipient(recipient: DeathRecipient, flags: number): void; 差异内容：1900005 | api/@ohos.rpc.d.ts |
| 新增错误码 | 类名：IRemoteObject； API声明：unregisterDeathRecipient(recipient: DeathRecipient, flags: number): void; 差异内容：NA | 类名：IRemoteObject； API声明：unregisterDeathRecipient(recipient: DeathRecipient, flags: number): void; 差异内容：1900005 | api/@ohos.rpc.d.ts |
| 删除错误码 | 类名：MessageSequence； API声明：readByteArray(): number[]; 差异内容：401 | 类名：MessageSequence； API声明：readByteArray(): number[]; 差异内容：NA | api/@ohos.rpc.d.ts |
| 删除错误码 | 类名：MessageSequence； API声明：readAshmem(): Ashmem; 差异内容：1900004,401 | 类名：MessageSequence； API声明：readAshmem(): Ashmem; 差异内容：NA | api/@ohos.rpc.d.ts |
| 错误码变更 | 类名：MessageSequence； API声明：writeAshmem(ashmem: Ashmem): void; 差异内容：1900003,401 | 类名：MessageSequence； API声明：writeAshmem(ashmem: Ashmem): void; 差异内容：1900009,401 | api/@ohos.rpc.d.ts |
