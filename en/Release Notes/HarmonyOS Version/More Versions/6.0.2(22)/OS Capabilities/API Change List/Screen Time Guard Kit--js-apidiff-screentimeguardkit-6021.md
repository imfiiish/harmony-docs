---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-6021
fileName: js-apidiff-screentimeguardkit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Screen Time Guard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: appPicker; API declaration: function startAppForm(context: common.Context, appSelection: guardService.AppInfo, appSubTitle: string, displayTrustApp: boolean): Promise<void>; Difference: function startAppForm(context: common.Context, appSelection: guardService.AppInfo, appSubTitle: string, displayTrustApp: boolean): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.appPicker.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: INVALID_PARAM = 1019000009 Difference: INVALID_PARAM = 1019000009 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategyType; API declaration: INCLUSIVE_DURATION_TYPE = 3 Difference: INCLUSIVE_DURATION_TYPE = 3 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
