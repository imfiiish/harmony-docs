---
title: "Media Library Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-medialibrarykit-510
fileName: js-apidiff-medialibrarykit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Media Library Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: MediaAssetManager; API declaration: static requestMovingPhoto(context: Context, asset: PhotoAsset, requestOptions: RequestOptions, dataHandler: MediaAssetDataHandler<MovingPhoto>): Promise<string>; Difference: NA | Class Name: MediaAssetManager; API declaration: static requestMovingPhoto(context: Context, asset: PhotoAsset, requestOptions: RequestOptions, dataHandler: MediaAssetDataHandler<MovingPhoto>): Promise<string>; Difference: 801 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoKeys; API declaration: MEDIA_SUFFIX = 'media_suffix' Difference: MEDIA_SUFFIX = 'media_suffix' | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export enum SingleSelectionMode Difference: export enum SingleSelectionMode | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: SingleSelectionMode; API declaration: BROWSER_MODE = 0 Difference: BROWSER_MODE = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: SingleSelectionMode; API declaration: SELECT_MODE = 1 Difference: SELECT_MODE = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: SingleSelectionMode; API declaration: BROWSER_AND_SELECT_MODE = 2 Difference: BROWSER_AND_SELECT_MODE = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| Initial version changed | Class Name: photoAccessHelper; API declaration: enum PhotoSubtype Difference: 10 | Class Name: photoAccessHelper; API declaration: enum PhotoSubtype Difference: 12 | api/@ohos.file.photoAccessHelper.d.ts |
| Initial version changed | Class Name: PhotoSubtype; API declaration: DEFAULT = 0 Difference: 10 | Class Name: PhotoSubtype; API declaration: DEFAULT = 0 Difference: 12 | api/@ohos.file.photoAccessHelper.d.ts |
| Initial version changed | Class Name: photoAccessHelper; API declaration: enum PositionType Difference: 10 | Class Name: photoAccessHelper; API declaration: enum PositionType Difference: 16 | api/@ohos.file.photoAccessHelper.d.ts |
| Initial version changed | Class Name: PositionType; API declaration: LOCAL = 1 Difference: 10 | Class Name: PositionType; API declaration: LOCAL = 1 Difference: 16 | api/@ohos.file.photoAccessHelper.d.ts |
| Initial version changed | Class Name: PositionType; API declaration: CLOUD = 2 Difference: 10 | Class Name: PositionType; API declaration: CLOUD = 2 Difference: 16 | api/@ohos.file.photoAccessHelper.d.ts |
| Initial version changed | Class Name: PhotoKeys; API declaration: POSITION = 'position' Difference: 10 | Class Name: PhotoKeys; API declaration: POSITION = 'position' Difference: 16 | api/@ohos.file.photoAccessHelper.d.ts |
| Initial version changed | Class Name: AlbumSubtype; API declaration: IMAGE = 1031 Difference: 11 | Class Name: AlbumSubtype; API declaration: IMAGE = 1031 Difference: 12 | api/@ohos.file.photoAccessHelper.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: BaseSelectOptions; API declaration: singleSelectionMode?: SingleSelectionMode; Difference: singleSelectionMode?: SingleSelectionMode; | api/@ohos.file.photoAccessHelper.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MovingPhotoViewAttribute; API declaration: enableAnalyzer(enabled: boolean): MovingPhotoViewAttribute; Difference: enableAnalyzer(enabled: boolean): MovingPhotoViewAttribute; | api/@ohos.multimedia.movingphotoview.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MovingPhotoViewController; API declaration: refreshMovingPhoto(); Difference: refreshMovingPhoto(); | api/@ohos.multimedia.movingphotoview.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoAccessHelper; API declaration: getSupportedPhotoFormats(photoType: PhotoType): Promise<Array<string>>; Difference: getSupportedPhotoFormats(photoType: PhotoType): Promise<Array<string>>; | api/@ohos.file.photoAccessHelper.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: MovingPhotoViewOptions; API declaration: imageAIOptions?: ImageAIOptions; Difference: imageAIOptions?: ImageAIOptions; | api/@ohos.multimedia.movingphotoview.d.ts |
