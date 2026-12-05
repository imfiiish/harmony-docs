---
title: "Core Vision Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corevisionkit-7001
fileName: js-apidiff-corevisionkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Core Vision Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace imageSuperResolution Difference：declare namespace imageSuperResolution | api/@hms.ai.vision.imageSuperResolution.d.ts |
| API added | NA | Class Name：imageSuperResolution； API declaration：export class ISPResponse Difference：export class ISPResponse | api/@hms.ai.vision.imageSuperResolution.d.ts |
| API added | NA | Class Name：ISPResponse； API declaration：pixelMap: image.PixelMap; Difference：pixelMap: image.PixelMap; | api/@hms.ai.vision.imageSuperResolution.d.ts |
| API added | NA | Class Name：imageSuperResolution； API declaration：class ImageSRAnalyzer Difference：class ImageSRAnalyzer | api/@hms.ai.vision.imageSuperResolution.d.ts |
| API added | NA | Class Name：ImageSRAnalyzer； API declaration：public static create(): Promise<ImageSRAnalyzer>; Difference：public static create(): Promise<ImageSRAnalyzer>; | api/@hms.ai.vision.imageSuperResolution.d.ts |
| API added | NA | Class Name：ImageSRAnalyzer； API declaration：process(request: visionBase.Request): Promise<ISPResponse>; Difference：process(request: visionBase.Request): Promise<ISPResponse>; | api/@hms.ai.vision.imageSuperResolution.d.ts |
| API added | NA | Class Name：ImageSRAnalyzer； API declaration：destroy(): Promise<void>; Difference：destroy(): Promise<void>; | api/@hms.ai.vision.imageSuperResolution.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace textSearchImage Difference：declare namespace textSearchImage | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：textSearchImage； API declaration：class ImageObject Difference：class ImageObject | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：ImageObject； API declaration：imagePath: string; Difference：imagePath: string; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：ImageObject； API declaration：scope: string; Difference：scope: string; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：ImageObject； API declaration：similarity: number; Difference：similarity: number; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：textSearchImage； API declaration：function init(): Promise<boolean>; Difference：function init(): Promise<boolean>; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：textSearchImage； API declaration：function insertImage(imagePath: string, scope: string): Promise<boolean>; Difference：function insertImage(imagePath: string, scope: string): Promise<boolean>; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：textSearchImage； API declaration：function search(query: string, scope: string, topKey?: number): Promise<ImageObject[]>; Difference：function search(query: string, scope: string, topKey?: number): Promise<ImageObject[]>; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：textSearchImage； API declaration：function deleteImage(imagePath: string, scope: string): Promise<boolean>; Difference：function deleteImage(imagePath: string, scope: string): Promise<boolean>; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：textSearchImage； API declaration：function clearData(): Promise<boolean>; Difference：function clearData(): Promise<boolean>; | api/@hms.ai.vision.textSearchImage.d.ts |
| API added | NA | Class Name：textSearchImage； API declaration：function release(): Promise<boolean>; Difference：function release(): Promise<boolean>; | api/@hms.ai.vision.textSearchImage.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.ai.vision.imageSuperResolution.d.ts Difference：CoreVisionKit | api/@hms.ai.vision.imageSuperResolution.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.ai.vision.textSearchImage.d.ts Difference：CoreVisionKit | api/@hms.ai.vision.textSearchImage.d.ts |
