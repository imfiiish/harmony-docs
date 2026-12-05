---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-mdmkit-7003
fileName: js-apidiff-mdmkit-7003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Release引入的API"
updated: "2026-11-30 09:44:19"
---
# MDM Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：deviceControl； API声明：function operateDevice(admin: Want, operation: Operation, addition?: string): void; 差异内容：NA | 类名：deviceControl； API声明：function operateDevice(admin: Want, operation: Operation, addition?: string): void; 差异内容：9201048 | api/@ohos.enterprise.deviceControl.d.ts |
| 删除错误码 | 类名：systemManager； API声明：function isOtaUpdateNonceEnable(admin: Want): boolean; 差异内容：801 | 类名：systemManager； API声明：function isOtaUpdateNonceEnable(admin: Want): boolean; 差异内容：NA | api/@ohos.enterprise.systemManager.d.ts |
| 权限变更 | 类名：usbManager； API声明：function getUsbStorageDeviceAccessPolicy(admin: Want \| null): UsbPolicy; 差异内容：ohos.permission.ENTERPRISE_MANAGE_USB or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS [since 26.0.0] | 类名：usbManager； API声明：function getUsbStorageDeviceAccessPolicy(admin: Want \| null): UsbPolicy; 差异内容：ohos.permission.ENTERPRISE_MANAGE_USB or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS | api/@ohos.enterprise.usbManager.d.ts |
| 函数变更 | 类名：restrictions； API声明：function getUserRestricted(admin: Want, settingsItem: SettingsForDevice): boolean; 差异内容：admin: Want | 类名：restrictions； API声明：function getUserRestricted(admin: Want \| null, settingsItem: SettingsForDevice): boolean; 差异内容：admin: Want \| null | api/@ohos.enterprise.restrictions.d.ts |
