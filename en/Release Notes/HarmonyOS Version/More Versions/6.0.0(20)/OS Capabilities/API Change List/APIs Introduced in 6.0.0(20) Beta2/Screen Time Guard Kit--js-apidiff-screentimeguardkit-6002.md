---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-6002
fileName: js-apidiff-screentimeguardkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:13"
---
# Screen Time Guard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: appPicker; API declaration: function startAppPicker(context: common.Context, appSelection: AppInfo): Promise<string[]>; Difference: appSelection: AppInfo | Class Name: appPicker; API declaration: function startAppPicker(context: common.Context, appSelection: guardService.AppInfo): Promise<string[]>; Difference: appSelection: guardService.AppInfo | api/@hms.utilityApplication.screenTimeGuard.appPicker.d.ts |
