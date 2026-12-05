---
title: "Media Library Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-medialibrarykit-6003
fileName: js-apidiff-medialibrarykit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Media Library Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: AlbumPickerComponent; API declaration: albumPickerController?: AlbumPickerController; Difference: albumPickerController?: AlbumPickerController; | api/@ohos.file.AlbumPickerComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare class AlbumPickerController Difference: export declare class AlbumPickerController | api/@ohos.file.AlbumPickerComponent.d.ets |
| API added | NA | Class Name: AlbumPickerController; API declaration: setFontSize(fontSize: number \| string): void; Difference: setFontSize(fontSize: number \| string): void; | api/@ohos.file.AlbumPickerComponent.d.ets |
| API added | NA | Class Name: photoAccessHelper; API declaration: enum NotifyChangeType Difference: enum NotifyChangeType | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: NotifyChangeType; API declaration: NOTIFY_CHANGE_ADD = 0 Difference: NOTIFY_CHANGE_ADD = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: NotifyChangeType; API declaration: NOTIFY_CHANGE_UPDATE = 1 Difference: NOTIFY_CHANGE_UPDATE = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: NotifyChangeType; API declaration: NOTIFY_CHANGE_REMOVE = 2 Difference: NOTIFY_CHANGE_REMOVE = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export class RecentPhotoOptions Difference: export class RecentPhotoOptions | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: RecentPhotoOptions; API declaration: period?: number; Difference: period?: number; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: RecentPhotoOptions; API declaration: MIMEType?: photoAccessHelper.PhotoViewMIMETypes; Difference: MIMEType?: photoAccessHelper.PhotoViewMIMETypes; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: RecentPhotoOptions; API declaration: photoSource?: PhotoSource; Difference: photoSource?: PhotoSource; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export class RecentPhotoInfo Difference: export class RecentPhotoInfo | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: RecentPhotoInfo; API declaration: dateTaken?: number; Difference: dateTaken?: number; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: RecentPhotoInfo; API declaration: identifier?: string; Difference: identifier?: string; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export enum PhotoSource Difference: export enum PhotoSource | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoSource; API declaration: ALL = 0 Difference: ALL = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoSource; API declaration: CAMERA = 1 Difference: CAMERA = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoSource; API declaration: SCREENSHOT = 2 Difference: SCREENSHOT = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: interface PhotoAssetChangeInfos Difference: interface PhotoAssetChangeInfos | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeInfos; API declaration: type: NotifyChangeType; Difference: type: NotifyChangeType; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeInfos; API declaration: assetChangeDatas: PhotoAssetChangeData[] \| null; Difference: assetChangeDatas: PhotoAssetChangeData[] \| null; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeInfos; API declaration: isForRecheck: boolean; Difference: isForRecheck: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: interface PhotoAssetChangeData Difference: interface PhotoAssetChangeData | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeData; API declaration: assetBeforeChange: PhotoAssetChangeInfo \| null; Difference: assetBeforeChange: PhotoAssetChangeInfo \| null; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeData; API declaration: assetAfterChange: PhotoAssetChangeInfo \| null; Difference: assetAfterChange: PhotoAssetChangeInfo \| null; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeData; API declaration: isContentChanged: boolean; Difference: isContentChanged: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeData; API declaration: isDeleted: boolean; Difference: isDeleted: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: interface PhotoAssetChangeInfo Difference: interface PhotoAssetChangeInfo | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeInfo; API declaration: uri: string; Difference: uri: string; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeInfo; API declaration: mediaType: PhotoType; Difference: mediaType: PhotoType; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAssetChangeInfo; API declaration: albumUri: string; Difference: albumUri: string; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: interface AlbumChangeInfos Difference: interface AlbumChangeInfos | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfos; API declaration: type: NotifyChangeType; Difference: type: NotifyChangeType; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfos; API declaration: albumChangeDatas: AlbumChangeData[] \| null; Difference: albumChangeDatas: AlbumChangeData[] \| null; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfos; API declaration: isForRecheck: boolean; Difference: isForRecheck: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: interface AlbumChangeData Difference: interface AlbumChangeData | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeData; API declaration: albumBeforeChange: AlbumChangeInfo \| null; Difference: albumBeforeChange: AlbumChangeInfo \| null; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeData; API declaration: albumAfterChange: AlbumChangeInfo \| null; Difference: albumAfterChange: AlbumChangeInfo \| null; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: interface AlbumChangeInfo Difference: interface AlbumChangeInfo | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: albumType: AlbumType; Difference: albumType: AlbumType; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: albumSubtype: AlbumSubtype; Difference: albumSubtype: AlbumSubtype; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: albumName: string; Difference: albumName: string; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: albumUri: string; Difference: albumUri: string; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: imageCount: number; Difference: imageCount: number; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: videoCount: number; Difference: videoCount: number; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: count: number; Difference: count: number; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: AlbumChangeInfo; API declaration: coverUri: string; Difference: coverUri: string; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: class PhotoViewMimeTypeFileSizeFilter Difference: class PhotoViewMimeTypeFileSizeFilter | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoViewMimeTypeFileSizeFilter; API declaration: photoViewMimeType: PhotoViewMIMETypes; Difference: photoViewMimeType: PhotoViewMIMETypes; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoViewMimeTypeFileSizeFilter; API declaration: sizeFilter: FileSizeFilter; Difference: sizeFilter: FileSizeFilter; | api/@ohos.file.photoAccessHelper.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: AlbumPickerOptions; API declaration: fontSize?: number \| string; Difference: fontSize?: number \| string; | api/@ohos.file.AlbumPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: BaseSelectOptions; API declaration: combinedMediaTypeFilter?: Array<string>; Difference: combinedMediaTypeFilter?: Array<string>; | api/@ohos.file.photoAccessHelper.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: BaseSelectOptions; API declaration: photoViewMimeTypeFileSizeFilters?: Array<PhotoViewMimeTypeFileSizeFilter>; Difference: photoViewMimeTypeFileSizeFilters?: Array<PhotoViewMimeTypeFileSizeFilter>; | api/@ohos.file.photoAccessHelper.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: PickerOptions; API declaration: gridStartOffset?: number; Difference: gridStartOffset?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: PickerOptions; API declaration: gridEndOffset?: number; Difference: gridEndOffset?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: RecentPhotoOptions; API declaration: isAutoRefreshSupported?: boolean; Difference: isAutoRefreshSupported?: boolean; | api/@ohos.file.RecentPhotoComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: RecentPhotoOptions; API declaration: colorMode?: PickerColorMode; Difference: colorMode?: PickerColorMode; | api/@ohos.file.RecentPhotoComponent.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MovingPhotoViewAttribute; API declaration: onPrepared(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; Difference: onPrepared(callback: MovingPhotoViewEventCallback): MovingPhotoViewAttribute; | api/@ohos.multimedia.movingphotoview.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoAccessHelper; API declaration: getRecentPhotoInfo(options?: RecentPhotoOptions): Promise<RecentPhotoInfo>; Difference: getRecentPhotoInfo(options?: RecentPhotoOptions): Promise<RecentPhotoInfo>; | api/@ohos.file.photoAccessHelper.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoAccessHelper; API declaration: on(type: 'photoChange', callback: Callback<PhotoAssetChangeInfos>): void; Difference: on(type: 'photoChange', callback: Callback<PhotoAssetChangeInfos>): void; | api/@ohos.file.photoAccessHelper.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoAccessHelper; API declaration: off(type: 'photoChange', callback?: Callback<PhotoAssetChangeInfos>): void; Difference: off(type: 'photoChange', callback?: Callback<PhotoAssetChangeInfos>): void; | api/@ohos.file.photoAccessHelper.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoAccessHelper; API declaration: on(type: 'photoAlbumChange', callback: Callback<AlbumChangeInfos>): void; Difference: on(type: 'photoAlbumChange', callback: Callback<AlbumChangeInfos>): void; | api/@ohos.file.photoAccessHelper.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoAccessHelper; API declaration: off(type: 'photoAlbumChange', callback?: Callback<AlbumChangeInfos>): void; Difference: off(type: 'photoAlbumChange', callback?: Callback<AlbumChangeInfos>): void; | api/@ohos.file.photoAccessHelper.d.ts |
