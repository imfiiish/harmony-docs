---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-7002
fileName: js-apidiff-telephonykit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：call； API declaration：function makeCallWithToken(phoneNumber: string, options?: MakeCallOptions): Promise<string>; Difference：function makeCallWithToken(phoneNumber: string, options?: MakeCallOptions): Promise<string>; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：call； API declaration：export enum CallTransferType Difference：export enum CallTransferType | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferType； API declaration：TRANSFER_TYPE_UNCONDITIONAL = 0 Difference：TRANSFER_TYPE_UNCONDITIONAL = 0 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferType； API declaration：TRANSFER_TYPE_BUSY = 1 Difference：TRANSFER_TYPE_BUSY = 1 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferType； API declaration：TRANSFER_TYPE_NO_REPLY = 2 Difference：TRANSFER_TYPE_NO_REPLY = 2 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferType； API declaration：TRANSFER_TYPE_NOT_REACHABLE = 3 Difference：TRANSFER_TYPE_NOT_REACHABLE = 3 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：MakeCallOptions； API declaration：isCustomAccessibility?: boolean; Difference：isCustomAccessibility?: boolean; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：call； API declaration：export interface CallTransferResult Difference：export interface CallTransferResult | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferResult； API declaration：status: TransferStatus; Difference：status: TransferStatus; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferResult； API declaration：startHour: number; Difference：startHour: number; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferResult； API declaration：startMinute: number; Difference：startMinute: number; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferResult； API declaration：endHour: number; Difference：endHour: number; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：CallTransferResult； API declaration：endMinute: number; Difference：endMinute: number; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：call； API declaration：export enum TransferStatus Difference：export enum TransferStatus | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：TransferStatus； API declaration：TRANSFER_DISABLE = 0 Difference：TRANSFER_DISABLE = 0 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：TransferStatus； API declaration：TRANSFER_ENABLE = 1 Difference：TRANSFER_ENABLE = 1 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name：data； API declaration：function showSystemApnSettings(context: Context): Promise<void>; Difference：function showSystemApnSettings(context: Context): Promise<void>; | api/@ohos.telephony.data.d.ts |
| API added | NA | Class Name：observer； API declaration：function onCommunicationStateChange(callback: Callback<boolean>, options?: ObserverOptions): void; Difference：function onCommunicationStateChange(callback: Callback<boolean>, options?: ObserverOptions): void; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name：observer； API declaration：function offCommunicationStateChange(callback: Callback<boolean>, options?: ObserverOptions): void; Difference：function offCommunicationStateChange(callback: Callback<boolean>, options?: ObserverOptions): void; | api/@ohos.telephony.observer.d.ts |
