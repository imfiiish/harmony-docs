---
title: "Image Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imagekit-510
fileName: js-apidiff-imagekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Image Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace videoProcessingEngine Difference: declare namespace videoProcessingEngine | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: videoProcessingEngine; API declaration: enum QualityLevel Difference: enum QualityLevel | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: QualityLevel; API declaration: NONE = 0 Difference: NONE = 0 | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: QualityLevel; API declaration: LOW = 1 Difference: LOW = 1 | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: QualityLevel; API declaration: MEDIUM = 2 Difference: MEDIUM = 2 | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: QualityLevel; API declaration: HIGH = 3 Difference: HIGH = 3 | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: videoProcessingEngine; API declaration: interface ImageProcessor Difference: interface ImageProcessor | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: ImageProcessor; API declaration: enhanceDetail(sourceImage: image.PixelMap, width: number, height: number, level?: QualityLevel): Promise<image.PixelMap>; Difference: enhanceDetail(sourceImage: image.PixelMap, width: number, height: number, level?: QualityLevel): Promise<image.PixelMap>; | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: ImageProcessor; API declaration: enhanceDetail(sourceImage: image.PixelMap, scale: number, level?: QualityLevel): Promise<image.PixelMap>; Difference: enhanceDetail(sourceImage: image.PixelMap, scale: number, level?: QualityLevel): Promise<image.PixelMap>; | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: ImageProcessor; API declaration: enhanceDetailSync(sourceImage: image.PixelMap, width: number, height: number, level?: QualityLevel): image.PixelMap; Difference: enhanceDetailSync(sourceImage: image.PixelMap, width: number, height: number, level?: QualityLevel): image.PixelMap; | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: ImageProcessor; API declaration: enhanceDetailSync(sourceImage: image.PixelMap, scale: number, level?: QualityLevel): image.PixelMap; Difference: enhanceDetailSync(sourceImage: image.PixelMap, scale: number, level?: QualityLevel): image.PixelMap; | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: videoProcessingEngine; API declaration: function initializeEnvironment(): Promise<void>; Difference: function initializeEnvironment(): Promise<void>; | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: videoProcessingEngine; API declaration: function deinitializeEnvironment(): Promise<void>; Difference: function deinitializeEnvironment(): Promise<void>; | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: videoProcessingEngine; API declaration: function create(): ImageProcessor; Difference: function create(): ImageProcessor; | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| API added | NA | Class Name: PixelMapFormat; API declaration: ARGB_8888 = 1 Difference: ARGB_8888 = 1 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: PixelMapFormat; API declaration: ASTC_4x4 = 102 Difference: ASTC_4x4 = 102 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum CropAndScaleStrategy Difference: enum CropAndScaleStrategy | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: CropAndScaleStrategy; API declaration: SCALE_FIRST = 1 Difference: SCALE_FIRST = 1 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: CropAndScaleStrategy; API declaration: CROP_FIRST = 2 Difference: CROP_FIRST = 2 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: interface PackingOptionsForSequence Difference: interface PackingOptionsForSequence | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: PackingOptionsForSequence; API declaration: frameCount: number; Difference: frameCount: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: PackingOptionsForSequence; API declaration: delayTimeList: Array<number>; Difference: delayTimeList: Array<number>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: PackingOptionsForSequence; API declaration: disposalTypes?: Array<number>; Difference: disposalTypes?: Array<number>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: PackingOptionsForSequence; API declaration: loopCount?: number; Difference: loopCount?: number; | api/@ohos.multimedia.image.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.multimedia.videoProcessingEngine.d.ts Difference: ImageKit | api/@ohos.multimedia.videoProcessingEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PixelMap; API declaration: createScaledPixelMap(x: number, y: number, level?: AntiAliasingLevel): Promise<PixelMap>; Difference: createScaledPixelMap(x: number, y: number, level?: AntiAliasingLevel): Promise<PixelMap>; | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PixelMap; API declaration: createScaledPixelMapSync(x: number, y: number, level?: AntiAliasingLevel): PixelMap; Difference: createScaledPixelMapSync(x: number, y: number, level?: AntiAliasingLevel): PixelMap; | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PixelMap; API declaration: cloneSync(): PixelMap; Difference: cloneSync(): PixelMap; | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PixelMap; API declaration: clone(): Promise<PixelMap>; Difference: clone(): Promise<PixelMap>; | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ImagePacker; API declaration: packToDataFromPixelmapSequence(pixelmapSequence: Array<PixelMap>, options: PackingOptionsForSequence): Promise<ArrayBuffer>; Difference: packToDataFromPixelmapSequence(pixelmapSequence: Array<PixelMap>, options: PackingOptionsForSequence): Promise<ArrayBuffer>; | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ImagePacker; API declaration: packToFileFromPixelmapSequence(pixelmapSequence: Array<PixelMap>, fd: number, options: PackingOptionsForSequence): Promise<void>; Difference: packToFileFromPixelmapSequence(pixelmapSequence: Array<PixelMap>, fd: number, options: PackingOptionsForSequence): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: DecodingOptions; API declaration: cropAndScaleStrategy?: CropAndScaleStrategy; Difference: cropAndScaleStrategy?: CropAndScaleStrategy; | api/@ohos.multimedia.image.d.ts |
