---
title: "Image Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-imagekit-26011
fileName: js-apidiff-imagekit-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# Image Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：AuxiliaryPicture； API声明：acquirePixelmap(): PixelMap \| null; 差异内容：acquirePixelmap(): PixelMap \| null; | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：AuxiliaryPictureType； API声明：OXY_MAP = 11 差异内容：OXY_MAP = 11 | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：AuxiliaryPictureType； API声明：MEL_MAP = 12 差异内容：MEL_MAP = 12 | api/@ohos.multimedia.image.d.ts |
| 新增API | NA | 类名：ImageReceiver； API声明：setMemoryName(name: string): void; 差异内容：setMemoryName(name: string): void; | api/@ohos.multimedia.image.d.ts |
| API从不支持元服务到支持元服务 | 类名：ImageSource； API声明：release(callback: AsyncCallback<void>): void; 差异内容：NA | 类名：ImageSource； API声明：release(callback: AsyncCallback<void>): void; 差异内容：atomicservice | api/@ohos.multimedia.image.d.ts |
| API从不支持元服务到支持元服务 | 类名：ImageSource； API声明：release(): Promise<void>; 差异内容：NA | 类名：ImageSource； API声明：release(): Promise<void>; 差异内容：atomicservice | api/@ohos.multimedia.image.d.ts |
