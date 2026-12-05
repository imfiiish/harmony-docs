---
title: "Media Library Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-medialibrarykit-b031
fileName: js-apidiff-medialibrarykit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# Media Library Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| syscap变更 | 类名：global； API声明： declare interface MovingPhotoViewOptions 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：global； API声明： declare interface MovingPhotoViewOptions 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewOptions； API声明：movingPhoto: photoAccessHelper.MovingPhoto; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewOptions； API声明：movingPhoto: photoAccessHelper.MovingPhoto; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewOptions； API声明：controller?: MovingPhotoViewController; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewOptions； API声明：controller?: MovingPhotoViewController; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：global； API声明： interface MovingPhotoViewInterface 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：global； API声明： interface MovingPhotoViewInterface 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：global； API声明：declare type MovingPhotoViewEventCallback = () => void; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：global； API声明：declare type MovingPhotoViewEventCallback = () => void; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：global； API声明： declare class MovingPhotoViewAttribute 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：global； API声明： declare class MovingPhotoViewAttribute 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewAttribute； API声明：muted(isMuted: boolean): MovingPhotoViewAttribute; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewAttribute； API声明：muted(isMuted: boolean): MovingPhotoViewAttribute; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewAttribute； API声明：objectFit(value: ImageFit): MovingPhotoViewAttribute; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewAttribute； API声明：objectFit(value: ImageFit): MovingPhotoViewAttribute; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewAttribute； API声明：onStart(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewAttribute； API声明：onStart(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewAttribute； API声明：onStop(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewAttribute； API声明：onStop(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewAttribute； API声明：onFinish(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewAttribute； API声明：onFinish(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewAttribute； API声明：onError(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewAttribute； API声明：onError(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：global； API声明： export class MovingPhotoViewController 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：global； API声明： export class MovingPhotoViewController 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewController； API声明：startPlayback(); 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewController； API声明：startPlayback(); 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：MovingPhotoViewController； API声明：stopPlayback(); 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：MovingPhotoViewController； API声明：stopPlayback(); 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：global； API声明：declare const MovingPhotoView: MovingPhotoViewInterface; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：global； API声明：declare const MovingPhotoView: MovingPhotoViewInterface; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| syscap变更 | 类名：global； API声明：declare const MovingPhotoViewInstance: MovingPhotoViewAttribute; 差异内容：SystemCapability.ArkUI.ArkUI.Full | 类名：global； API声明：declare const MovingPhotoViewInstance: MovingPhotoViewAttribute; 差异内容：SystemCapability.FileManagement.PhotoAccessHelper.Core | api/@ohos.multimedia.movingphotoview.d.ts |
| 新增API | NA | 类名：MovingPhotoViewAttribute； API声明：onPause(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; 差异内容：onPause(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; | api/@ohos.multimedia.movingphotoview.d.ts |
| 新增API | NA | 类名：RecommendationType； API声明：FEATURED_SINGLE_PORTRAIT = 10 差异内容：FEATURED_SINGLE_PORTRAIT = 10 | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：BaseSelectOptions； API声明：isPreviewForSingleSelectionSupported?: boolean; 差异内容：isPreviewForSingleSelectionSupported?: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：PhotoSelectOptions； API声明：isOriginalSupported?: boolean; 差异内容：isOriginalSupported?: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：PhotoSelectOptions； API声明：subWindowName?: string; 差异内容：subWindowName?: string; | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：MediaAssetChangeRequest； API声明：discardCameraPhoto(): void; 差异内容：discardCameraPhoto(): void; | api/@ohos.file.photoAccessHelper.d.ts |
| 起始版本有变化 | 类名：global； API声明： export class MovingPhotoViewController 差异内容：11 | 类名：global； API声明： export class MovingPhotoViewController 差异内容：12 | api/@ohos.multimedia.movingphotoview.d.ts |
