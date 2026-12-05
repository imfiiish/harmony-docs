---
title: "Live View Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-liveviewkit-6003
fileName: js-apidiff-liveviewkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Live View Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: liveViewManager; API declaration: export enum BackgroundType Difference: export enum BackgroundType | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: BackgroundType; API declaration: SYS_BACKGROUND_UNDEFINED = 0 Difference: SYS_BACKGROUND_UNDEFINED = 0 | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: BackgroundType; API declaration: SYS_BACKGROUND_FLIGHT_MOON = 100 Difference: SYS_BACKGROUND_FLIGHT_MOON = 100 | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: BackgroundType; API declaration: SYS_BACKGROUND_FLIGHT_SUNSET = 101 Difference: SYS_BACKGROUND_FLIGHT_SUNSET = 101 | api/@hms.core.liveview.liveViewManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PrimaryData; API declaration: backgroundType?: BackgroundType; Difference: backgroundType?: BackgroundType; | api/@hms.core.liveview.liveViewManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CapsuleData; API declaration: tailIcon?: string \| image.PixelMap; Difference: tailIcon?: string \| image.PixelMap; | api/@hms.core.liveview.liveViewManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CapsuleData; API declaration: isTailIconDisplayed?: boolean; Difference: isTailIconDisplayed?: boolean; | api/@hms.core.liveview.liveViewManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ProgressCapsule; API declaration: content?: string; Difference: content?: string; | api/@hms.core.liveview.liveViewManager.d.ts |
