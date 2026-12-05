---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-camerakit-6011
fileName: js-apidiff-camerakit-6011
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.1(21) > OS平台能力 > API变更清单 > 6.0.1(21) Beta1引入的API"
updated: "2026-11-30 09:44:19"
---
# Camera Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：camera； API声明：enum PhotoQualityPrioritization 差异内容：enum PhotoQualityPrioritization | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：PhotoQualityPrioritization； API声明：HIGH_QUALITY = 0 差异内容：HIGH_QUALITY = 0 | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：PhotoQualityPrioritization； API声明：SPEED = 1 差异内容：SPEED = 1 | api/@ohos.multimedia.camera.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：PhotoOutput； API声明：isPhotoQualityPrioritizationSupported(qualityPrioritization: PhotoQualityPrioritization): boolean; 差异内容：isPhotoQualityPrioritizationSupported(qualityPrioritization: PhotoQualityPrioritization): boolean; | api/@ohos.multimedia.camera.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：PhotoOutput； API声明：setPhotoQualityPrioritization(qualityPrioritization: PhotoQualityPrioritization): void; 差异内容：setPhotoQualityPrioritization(qualityPrioritization: PhotoQualityPrioritization): void; | api/@ohos.multimedia.camera.d.ts |
