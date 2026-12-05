---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-7003
fileName: js-apidiff-basicserviceskit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:05"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：DistributedAccountAbility； API declaration：setOsAccountDistributedInfo(accountInfo: DistributedInfo, callback: AsyncCallback<void>): void; Difference：NA | Class Name：DistributedAccountAbility； API declaration：setOsAccountDistributedInfo(accountInfo: DistributedInfo, callback: AsyncCallback<void>): void; Difference：12300406 | api/@ohos.account.distributedAccount.d.ts |
| Error code added | Class Name：DistributedAccountAbility； API declaration：setOsAccountDistributedInfo(accountInfo: DistributedInfo): Promise<void>; Difference：NA | Class Name：DistributedAccountAbility； API declaration：setOsAccountDistributedInfo(accountInfo: DistributedInfo): Promise<void>; Difference：12300406 | api/@ohos.account.distributedAccount.d.ts |
| API added | NA | Class Name：Options； API declaration：keepTopLevelFolder?: boolean; Difference：keepTopLevelFolder?: boolean; | api/@ohos.zlib.d.ts |
| API added | NA | Class Name：DeviceResponse； API declaration：sdkMinorApiVersion?: number; Difference：sdkMinorApiVersion?: number; | api/@system.device.d.ts |
| API added | NA | Class Name：DeviceResponse； API declaration：sdkPatchApiVersion?: number; Difference：sdkPatchApiVersion?: number; | api/@system.device.d.ts |
