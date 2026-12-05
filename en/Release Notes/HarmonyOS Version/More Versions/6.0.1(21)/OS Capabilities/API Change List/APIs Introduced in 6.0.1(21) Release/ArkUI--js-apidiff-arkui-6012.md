---
title: "ArkUI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkui-6012
fileName: js-apidiff-arkui-6012
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Release"
updated: "2026-09-14 03:12:09"
---
# ArkUI

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Syscap Changed | Class Name: RenderNode; API declaration: get shapeClip(): ShapeClip; Difference: SystemCapability.ArkUI.ArkUI.clip | Class Name: RenderNode; API declaration: get shapeClip(): ShapeClip; Difference: SystemCapability.ArkUI.ArkUI.Full | api/arkui/RenderNode.d.ts |
| Function changed | Class Name: CommonMethod; API declaration: onVisibleAreaApproximateChange(options: VisibleAreaEventOptions, event: VisibleAreaChangeCallback \| undefined): void; Difference: NA | Class Name: CommonMethod; API declaration: onVisibleAreaApproximateChange(options: VisibleAreaEventOptions, event: VisibleAreaChangeCallback \| undefined): T; Difference: T | component/common.d.ts |
| API added | NA | Class Name: global; API declaration: declare class ContentTransitionEffect Difference: declare class ContentTransitionEffect | component/common.d.ts |
| API added | NA | Class Name: ContentTransitionEffect; API declaration: static get IDENTITY(): ContentTransitionEffect; Difference: static get IDENTITY(): ContentTransitionEffect; | component/common.d.ts |
| API added | NA | Class Name: ContentTransitionEffect; API declaration: static get OPACITY(): ContentTransitionEffect; Difference: static get OPACITY(): ContentTransitionEffect; | component/common.d.ts |
| API added | NA | Class Name: ImageAttribute; API declaration: contentTransition(transition: ContentTransitionEffect): ImageAttribute; Difference: contentTransition(transition: ContentTransitionEffect): ImageAttribute; | component/image.d.ts |
| API added | NA | Class Name: PosterOptions; API declaration: contentTransitionEffect?: ContentTransitionEffect; Difference: contentTransitionEffect?: ContentTransitionEffect; | component/video.d.ts |
