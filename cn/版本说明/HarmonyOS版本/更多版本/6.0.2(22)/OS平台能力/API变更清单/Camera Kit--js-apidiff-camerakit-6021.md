---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-camerakit-6021
fileName: js-apidiff-camerakit-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# Camera Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：CameraInput； API声明：isPhysicalCameraOrientationVariable(): boolean; 差异内容：isPhysicalCameraOrientationVariable(): boolean; | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：CameraInput； API声明：getPhysicalCameraOrientation(): number; 差异内容：getPhysicalCameraOrientation(): number; | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：CameraInput； API声明：usePhysicalCameraOrientation(isUsed: boolean): void; 差异内容：usePhysicalCameraOrientation(isUsed: boolean): void; | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：VideoSession； API声明：onIsoInfoChange(callback: Callback<IsoInfo>): void; 差异内容：onIsoInfoChange(callback: Callback<IsoInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：VideoSession； API声明：offIsoInfoChange(callback?: Callback<IsoInfo>): void; 差异内容：offIsoInfoChange(callback?: Callback<IsoInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：camera； API声明：interface IsoInfo 差异内容：interface IsoInfo | api/@ohos.multimedia.camera.d.ts |
| 新增API | NA | 类名：IsoInfo； API声明：readonly iso?: number; 差异内容：readonly iso?: number; | api/@ohos.multimedia.camera.d.ts |
