---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-6111
fileName: js-apidiff-screentimeguardkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:13"
---
# Screen Time Guard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: guardService; API declaration: function requestUserAuth(context: common.UIAbilityContext, appConfig: AppConfig): Promise<void>; Difference: function requestUserAuth(context: common.UIAbilityContext, appConfig: AppConfig): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: SYSCAP_UNSUPPORTED_DEVICE = 1019000010 Difference: SYSCAP_UNSUPPORTED_DEVICE = 1019000010 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: interface AppConfig Difference: interface AppConfig | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: AppConfig; API declaration: isSupportAppUninstall: boolean; Difference: isSupportAppUninstall: boolean; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
