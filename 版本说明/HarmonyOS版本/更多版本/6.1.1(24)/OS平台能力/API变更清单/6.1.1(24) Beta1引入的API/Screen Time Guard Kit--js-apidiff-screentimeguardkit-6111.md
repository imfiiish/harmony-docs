---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-6111
fileName: js-apidiff-screentimeguardkit-6111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.1(24) > OS平台能力 > API变更清单 > 6.1.1(24) Beta1引入的API"
updated: "2026-11-30 09:44:21"
---
# Screen Time Guard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：guardService； API声明：function requestUserAuth(context: common.UIAbilityContext, appConfig: AppConfig): Promise<void>; 差异内容：function requestUserAuth(context: common.UIAbilityContext, appConfig: AppConfig): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| 新增API | NA | 类名：GuardServiceErrorCode； API声明：SYSCAP_UNSUPPORTED_DEVICE = 1019000010 差异内容：SYSCAP_UNSUPPORTED_DEVICE = 1019000010 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| 新增API | NA | 类名：guardService； API声明：interface AppConfig 差异内容：interface AppConfig | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| 新增API | NA | 类名：AppConfig； API声明：isSupportAppUninstall: boolean; 差异内容：isSupportAppUninstall: boolean; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
