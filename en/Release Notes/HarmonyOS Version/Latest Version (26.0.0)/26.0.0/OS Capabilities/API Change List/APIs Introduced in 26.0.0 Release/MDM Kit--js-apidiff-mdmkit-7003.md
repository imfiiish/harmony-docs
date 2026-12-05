---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-7003
fileName: js-apidiff-mdmkit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:05"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：deviceControl； API declaration：function operateDevice(admin: Want, operation: Operation, addition?: string): void; Difference：NA | Class Name：deviceControl； API declaration：function operateDevice(admin: Want, operation: Operation, addition?: string): void; Difference：9201048 | api/@ohos.enterprise.deviceControl.d.ts |
| Error code deleted | Class Name：systemManager； API declaration：function isOtaUpdateNonceEnable(admin: Want): boolean; Difference：801 | Class Name：systemManager； API declaration：function isOtaUpdateNonceEnable(admin: Want): boolean; Difference：NA | api/@ohos.enterprise.systemManager.d.ts |
| Permission changed | Class Name：usbManager； API declaration：function getUsbStorageDeviceAccessPolicy(admin: Want \| null): UsbPolicy; Difference：ohos.permission.ENTERPRISE_MANAGE_USB or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS [since 26.0.0] | Class Name：usbManager； API declaration：function getUsbStorageDeviceAccessPolicy(admin: Want \| null): UsbPolicy; Difference：ohos.permission.ENTERPRISE_MANAGE_USB or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS | api/@ohos.enterprise.usbManager.d.ts |
| Function changed | Class Name：restrictions； API declaration：function getUserRestricted(admin: Want, settingsItem: SettingsForDevice): boolean; Difference：admin: Want | Class Name：restrictions； API declaration：function getUserRestricted(admin: Want \| null, settingsItem: SettingsForDevice): boolean; Difference：admin: Want \| null | api/@ohos.enterprise.restrictions.d.ts |
