---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-6002
fileName: js-apidiff-screentimeguardkit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:21"
---
# Screen Time Guard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 函数变更 | 类名：appPicker； API声明：function startAppPicker(context: common.Context, appSelection: AppInfo): Promise<string[]>; 差异内容：appSelection: AppInfo | 类名：appPicker； API声明：function startAppPicker(context: common.Context, appSelection: guardService.AppInfo): Promise<string[]>; 差异内容：appSelection: guardService.AppInfo | api/@hms.utilityApplication.screenTimeGuard.appPicker.d.ts |
