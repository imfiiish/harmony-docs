---
title: "ArkWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkweb-7002
fileName: js-apidiff-arkweb-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# ArkWeb

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name：MessageLevel； API declaration：Log Difference：NA | Class Name：MessageLevel； API declaration：Log = 5 Difference：26.0.0 | component/web.d.ts |
| Error code added | Class Name：WebviewController； API declaration：loadData(data: string, mimeType: string, encoding: string, baseUrl?: string, historyUrl?: string): void; Difference：NA | Class Name：WebviewController； API declaration：loadData(data: string, mimeType: string, encoding: string, baseUrl?: string, historyUrl?: string): void; Difference：17100002 | api/@ohos.web.webview.d.ts |
| Enumerated value assignment changed | Class Name：MessageLevel； API declaration：Debug Difference：0 | Class Name：MessageLevel； API declaration：Debug = 1 Difference：1 | component/web.d.ts |
| Enumerated value assignment changed | Class Name：MessageLevel； API declaration：Error Difference：1 | Class Name：MessageLevel； API declaration：Error = 4 Difference：4 | component/web.d.ts |
| Enumerated value assignment changed | Class Name：MessageLevel； API declaration：Log Difference：3 | Class Name：MessageLevel； API declaration：Log = 5 Difference：5 | component/web.d.ts |
| Enumerated value assignment changed | Class Name：MessageLevel； API declaration：Warn Difference：4 | Class Name：MessageLevel； API declaration：Warn = 3 Difference：3 | component/web.d.ts |
| API added | NA | Class Name：WebviewController； API declaration：executeAIPageCommand(command: string): Promise<string>; Difference：executeAIPageCommand(command: string): Promise<string>; | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：ScrollbarMode； API declaration：OVERLAY_VISUAL_SCROLLBAR = 2 Difference：OVERLAY_VISUAL_SCROLLBAR = 2 | api/@ohos.web.webview.d.ts |
| API added | NA | Class Name：WebAttribute； API declaration：enableFullscreenVideoOverlay(enabled: boolean): WebAttribute; Difference：enableFullscreenVideoOverlay(enabled: boolean): WebAttribute; | component/web.d.ts |
