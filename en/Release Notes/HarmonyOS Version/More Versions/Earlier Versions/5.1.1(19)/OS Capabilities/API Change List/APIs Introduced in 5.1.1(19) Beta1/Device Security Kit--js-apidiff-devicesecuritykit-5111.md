---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-5111
fileName: js-apidiff-devicesecuritykit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: antifraudPicker; API declaration: interface AntifraudAppOptions Difference: interface AntifraudAppOptions | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: AntifraudAppOptions; API declaration: maxSelectNumber?: number; Difference: maxSelectNumber?: number; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: antifraudPicker; API declaration: interface AntifraudAppResult Difference: interface AntifraudAppResult | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: AntifraudAppResult; API declaration: appInfo: SingleAntifraudAppInfo[]; Difference: appInfo: SingleAntifraudAppInfo[]; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: antifraudPicker; API declaration: interface SingleAntifraudAppInfo Difference: interface SingleAntifraudAppInfo | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: applicationName: string; Difference: applicationName: string; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: bundleName: string; Difference: bundleName: string; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: versionCode: number; Difference: versionCode: number; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: versionName: string; Difference: versionName: string; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: installTime: number; Difference: installTime: number; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: appId: string; Difference: appId: string; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: label: string; Difference: label: string; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: SingleAntifraudAppInfo; API declaration: installSource: string; Difference: installSource: string; | api/@hms.security.antifraudPicker.d.ts |
| API added | NA | Class Name: antifraudPicker; API declaration: function selectFraudApp(context: common.Context, options?: AntifraudAppOptions): Promise<AntifraudAppResult>; Difference: function selectFraudApp(context: common.Context, options?: AntifraudAppOptions): Promise<AntifraudAppResult>; | api/@hms.security.antifraudPicker.d.ts |
