---
title: "Live View Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-liveviewkit-5111
fileName: js-apidiff-liveviewkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Live View Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: liveViewManager; API declaration: export interface ServiceButton Difference: export interface ServiceButton | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: ServiceButton; API declaration: name?: string; Difference: name?: string; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: ServiceButton; API declaration: clickAction?: WantAgent; Difference: clickAction?: WantAgent; | api/@hms.core.liveview.liveViewManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LayoutData; API declaration: isServiceButtonsDisplayed?: boolean; Difference: isServiceButtonsDisplayed?: boolean; | api/@hms.core.liveview.liveViewManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LayoutData; API declaration: serviceButtons?: Array<ServiceButton>; Difference: serviceButtons?: Array<ServiceButton>; | api/@hms.core.liveview.liveViewManager.d.ts |
