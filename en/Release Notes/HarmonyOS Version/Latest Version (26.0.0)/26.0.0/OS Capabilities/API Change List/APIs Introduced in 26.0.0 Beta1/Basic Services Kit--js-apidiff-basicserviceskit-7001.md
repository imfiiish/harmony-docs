---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-7001
fileName: js-apidiff-basicserviceskit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：PasteData； API declaration：addRecord(mimeType: string, value: ValueType): void; Difference：NA | Class Name：PasteData； API declaration：addRecord(mimeType: string, value: ValueType): void; Difference：12900002 | api/@ohos.pasteboard.d.ts |
| Permission changed | Class Name：SystemPasteboard； API declaration：getData(callback: AsyncCallback<PasteData>): void; Difference：ohos.permission.READ_PASTEBOARD | Class Name：SystemPasteboard； API declaration：getData(callback: AsyncCallback<PasteData>): void; Difference：ohos.permission.READ_PASTEBOARD [since 12] | api/@ohos.pasteboard.d.ts |
| Permission changed | Class Name：SystemPasteboard； API declaration：getData(): Promise<PasteData>; Difference：ohos.permission.READ_PASTEBOARD | Class Name：SystemPasteboard； API declaration：getData(): Promise<PasteData>; Difference：ohos.permission.READ_PASTEBOARD [since 12] | api/@ohos.pasteboard.d.ts |
| Permission changed | Class Name：SystemPasteboard； API declaration：getDataSync(): PasteData; Difference：ohos.permission.READ_PASTEBOARD | Class Name：SystemPasteboard； API declaration：getDataSync(): PasteData; Difference：ohos.permission.READ_PASTEBOARD [since 12] | api/@ohos.pasteboard.d.ts |
| API added | NA | Class Name：settings； API declaration：function openMobileNetworkSettingsPage(context: Context): void; Difference：function openMobileNetworkSettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name：settings； API declaration：function openDisplaySettingsPage(context: Context): void; Difference：function openDisplaySettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name：settings； API declaration：function openScreenRefreshRateSettingsPage(context: Context): void; Difference：function openScreenRefreshRateSettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name：settings； API declaration：function openSoundSettingsPage(context: Context): void; Difference：function openSoundSettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name：settings； API declaration：function openAboutDeviceSettingsPage(context: Context): void; Difference：function openAboutDeviceSettingsPage(context: Context): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name：settings； API declaration：function openAppDetailSettingsPage(context: Context, bundleName: string, appIndex?: number): void; Difference：function openAppDetailSettingsPage(context: Context, bundleName: string, appIndex?: number): void; | api/@ohos.settings.d.ts |
| API added | NA | Class Name：osAccount； API declaration：function isDomainAccountSupported(): Promise<boolean>; Difference：function isDomainAccountSupported(): Promise<boolean>; | api/@ohos.account.osAccount.d.ts |
| API added | NA | Class Name：AccountManager； API declaration：getOsAccountNameByLocalId(localId: number): Promise<string>; Difference：getOsAccountNameByLocalId(localId: number): Promise<string>; | api/@ohos.account.osAccount.d.ts |
| API added | NA | Class Name：AccountManager； API declaration：getOsAccountLocalIds(): Promise<number[]>; Difference：getOsAccountLocalIds(): Promise<number[]>; | api/@ohos.account.osAccount.d.ts |
| API added | NA | Class Name：DomainAccountInfo； API declaration：additionalInfo?: Record<string, Object>; Difference：additionalInfo?: Record<string, Object>; | api/@ohos.account.osAccount.d.ts |
| API added | NA | Class Name：SuppressWarningsType； API declaration：PERMISSION = 'permission' Difference：PERMISSION = 'permission' | api/@ohos.annotation.d.ets |
| API added | NA | Class Name：deviceInfo； API declaration：const sdkMinorApiVersion: number; Difference：const sdkMinorApiVersion: number; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name：deviceInfo； API declaration：const sdkPatchApiVersion: number; Difference：const sdkPatchApiVersion: number; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name：deviceInfo； API declaration：function apiAvailable(version: string \| number): boolean; Difference：function apiAvailable(version: string \| number): boolean; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name：deviceInfo； API declaration：const deviceColor: string; Difference：const deviceColor: string; | api/@ohos.deviceInfo.d.ts |
| Initial version changed | Class Name：commonEventManager； API declaration：export type CommonEventSubscribeInfo = _CommonEventSubscribeInfo; Difference：10 | Class Name：commonEventManager； API declaration：export type CommonEventSubscribeInfo = _CommonEventSubscribeInfo; Difference：11 | api/@ohos.commonEventManager.d.ts |
