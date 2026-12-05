---
title: "Image Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-imagekit-6001
fileName: js-apidiff-imagekit-6001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# Image Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：image； API声明：function createPixelMapUsingAllocator(colors: ArrayBuffer, options: InitializationOptions, allocatorType?: AllocatorType): Promise<PixelMap>; 差异内容：function createPixelMapUsingAllocator(colors: ArrayBuffer, options: InitializationOptions, allocatorType?: AllocatorType): Promise<PixelMap>; | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：image； API声明：function createPixelMapUsingAllocatorSync(colors: ArrayBuffer, options: InitializationOptions, allocatorType?: AllocatorType): PixelMap; 差异内容：function createPixelMapUsingAllocatorSync(colors: ArrayBuffer, options: InitializationOptions, allocatorType?: AllocatorType): PixelMap; | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：image； API声明：function createPixelMapUsingAllocatorSync(options: InitializationOptions, allocatorType?: AllocatorType): PixelMap; 差异内容：function createPixelMapUsingAllocatorSync(options: InitializationOptions, allocatorType?: AllocatorType): PixelMap; | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：image； API声明：function getImageSourceSupportedFormats(): string[]; 差异内容：function getImageSourceSupportedFormats(): string[]; | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：image； API声明：function getImagePackerSupportedFormats(): string[]; 差异内容：function getImagePackerSupportedFormats(): string[]; | api/@ohos.multimedia.image.d.ts |
