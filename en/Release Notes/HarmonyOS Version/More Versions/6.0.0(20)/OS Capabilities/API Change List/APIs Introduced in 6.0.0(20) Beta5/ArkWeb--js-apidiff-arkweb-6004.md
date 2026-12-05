---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-6004
fileName: js-apidiff-arkweb-6004
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta5"
updated: "2026-09-14 03:12:09"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: WebviewController; API declaration: getPageOffset(): ScrollOffset; Difference: NA | Class Name: WebviewController; API declaration: getPageOffset(): ScrollOffset; Difference: 801 | api/@ohos.web.webview.d.ts |
| Error code added | Class Name: WebviewController; API declaration: getProgress(): number; Difference: NA | Class Name: WebviewController; API declaration: getProgress(): number; Difference: 801 | api/@ohos.web.webview.d.ts |
| Error code added | Class Name: WebviewController; API declaration: avoidVisibleViewportBottom(avoidHeight: number): void; Difference: NA | Class Name: WebviewController; API declaration: avoidVisibleViewportBottom(avoidHeight: number): void; Difference: 801 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: webview; API declaration: enum ArkWebEngineVersion Difference: enum ArkWebEngineVersion | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: ArkWebEngineVersion; API declaration: SYSTEM_DEFAULT = 0 Difference: SYSTEM_DEFAULT = 0 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: ArkWebEngineVersion; API declaration: M114 = 1 Difference: M114 = 1 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name: ArkWebEngineVersion; API declaration: M132 = 2 Difference: M132 = 2 | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static setActiveWebEngineVersion(engineVersion: ArkWebEngineVersion): void; Difference: static setActiveWebEngineVersion(engineVersion: ArkWebEngineVersion): void; | api/@ohos.web.webview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: WebviewController; API declaration: static getActiveWebEngineVersion(): ArkWebEngineVersion; Difference: static getActiveWebEngineVersion(): ArkWebEngineVersion; | api/@ohos.web.webview.d.ts |
