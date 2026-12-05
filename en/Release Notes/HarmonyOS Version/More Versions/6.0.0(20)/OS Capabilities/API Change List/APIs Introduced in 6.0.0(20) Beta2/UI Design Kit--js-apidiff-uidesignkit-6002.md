---
title: "UI Design Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-uidesignkit-6002
fileName: js-apidiff-uidesignkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:13"
---
# UI Design Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: HdsTabsController; API declaration: bindScroller(value: number, scroller: Scroller): void; Difference: NA | Class Name: HdsTabsController; API declaration: bindScroller(value: number, scroller: Scroller, parentScroller?: Scroller): void; Difference: parentScroller?: Scroller | api/@hms.hds.hdsBaseComponent.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: HdsTabsAttribute; API declaration: onTabBarClick(event: Callback<number>): HdsTabsAttribute; Difference: onTabBarClick(event: Callback<number>): HdsTabsAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SnackBarStyleOptions; API declaration: pressBackCallback?: Callback<void>; Difference: pressBackCallback?: Callback<void>; | api/@hms.hds.HdsSnackBar.d.ets |
