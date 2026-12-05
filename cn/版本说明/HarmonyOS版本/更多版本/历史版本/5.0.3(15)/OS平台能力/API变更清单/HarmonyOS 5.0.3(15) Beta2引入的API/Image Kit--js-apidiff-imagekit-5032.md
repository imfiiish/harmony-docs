---
title: "Image Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-imagekit-5032
fileName: js-apidiff-imagekit-5032
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.3(15) > OS平台能力 > API变更清单 > HarmonyOS 5.0.3(15) Beta2引入的API"
updated: "2026-11-30 09:44:37"
---
# Image Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：image； API声明： enum AllocatorType 差异内容： enum AllocatorType | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：AllocatorType； API声明：AUTO = 0 差异内容：AUTO = 0 | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：AllocatorType； API声明：DMA = 1 差异内容：DMA = 1 | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：AllocatorType； API声明：SHARE_MEMORY = 2 差异内容：SHARE_MEMORY = 2 | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：ImageSource； API声明：createPixelMapUsingAllocator(options?: DecodingOptions, allocatorType?: AllocatorType): Promise<PixelMap>; 差异内容：createPixelMapUsingAllocator(options?: DecodingOptions, allocatorType?: AllocatorType): Promise<PixelMap>; | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：ImageSource； API声明：createPixelMapUsingAllocatorSync(options?: DecodingOptions, allocatorType?: AllocatorType): PixelMap; 差异内容：createPixelMapUsingAllocatorSync(options?: DecodingOptions, allocatorType?: AllocatorType): PixelMap; | api/@ohos.multimedia.image.d.ts |
