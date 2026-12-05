---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-b031
fileName: js-apidiff-devicesecuritykit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:37"
---
# Device Security Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 权限变更 | 类名：trustedAppService； API声明：function getCurrentSecureLocation(timeout: number, priority: LocatingPriority): Promise<SecureLocation>; 差异内容：ohos.permission.APPROXIMATELY_LOCATION | 类名：trustedAppService； API声明：function getCurrentSecureLocation(timeout: number, priority: LocatingPriority): Promise<SecureLocation>; 差异内容：ohos.permission.LOCATION and ohos.permission.APPROXIMATELY_LOCATION | api/@hms.security.trustedAppService.d.ts |
