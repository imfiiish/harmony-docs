---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-6021
fileName: js-apidiff-screentimeguardkit-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# Screen Time Guard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：appPicker； API声明：function startAppForm(context: common.Context, appSelection: guardService.AppInfo, appSubTitle: string, displayTrustApp: boolean): Promise<void>; 差异内容：function startAppForm(context: common.Context, appSelection: guardService.AppInfo, appSubTitle: string, displayTrustApp: boolean): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.appPicker.d.ts |
| 新增API | NA | 类名：GuardServiceErrorCode； API声明：INVALID_PARAM = 1019000009 差异内容：INVALID_PARAM = 1019000009 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| 新增API | NA | 类名：TimeStrategyType； API声明：INCLUSIVE_DURATION_TYPE = 3 差异内容：INCLUSIVE_DURATION_TYPE = 3 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
