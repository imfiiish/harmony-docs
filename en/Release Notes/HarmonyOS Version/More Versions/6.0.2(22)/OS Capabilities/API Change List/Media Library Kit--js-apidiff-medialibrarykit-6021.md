---
title: "Media Library Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-medialibrarykit-6021
fileName: js-apidiff-medialibrarykit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Media Library Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: PhotoKeys; API declaration: OWNER_ALBUM_ID = 'owner_album_id' Difference: OWNER_ALBUM_ID = 'owner_album_id' | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoKeys; API declaration: ASPECT_RATIO = 'aspect_ratio' Difference: ASPECT_RATIO = 'aspect_ratio' | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: enum FusionAssetType Difference: enum FusionAssetType | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoAccessHelper; API declaration: getAlbumIdByLpath(lpath: string): Promise<number>; Difference: getAlbumIdByLpath(lpath: string): Promise<number>; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: BaseSelectOptions; API declaration: isMovingPhotoBadgeShown?: boolean; Difference: isMovingPhotoBadgeShown?: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: BaseSelectOptions; API declaration: assetFilter?: Array<OperationItem>; Difference: assetFilter?: Array<OperationItem>; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export enum MovingPhotoBadgeStateType Difference: export enum MovingPhotoBadgeStateType | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: MovingPhotoBadgeStateType; API declaration: NOT_MOVING_PHOTO = 0 Difference: NOT_MOVING_PHOTO = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: MovingPhotoBadgeStateType; API declaration: MOVING_PHOTO_ENABLED = 1 Difference: MOVING_PHOTO_ENABLED = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: MovingPhotoBadgeStateType; API declaration: MOVING_PHOTO_DISABLED = 2 Difference: MOVING_PHOTO_DISABLED = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export type OperationValueType = number \| string \| boolean; Difference: export type OperationValueType = number \| string \| boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export class OperationItem Difference: export class OperationItem | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationItem; API declaration: operationType: OperationType; Difference: operationType: OperationType; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationItem; API declaration: field?: PhotoKeys; Difference: field?: PhotoKeys; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationItem; API declaration: value?: Array<OperationValueType>; Difference: value?: Array<OperationValueType>; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoSelectResult; API declaration: movingPhotoBadgeStates: Array<MovingPhotoBadgeStateType>; Difference: movingPhotoBadgeStates: Array<MovingPhotoBadgeStateType>; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: export enum OperationType Difference: export enum OperationType | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: EQUAL_TO = 1 Difference: EQUAL_TO = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: NOT_EQUAL_TO = 2 Difference: NOT_EQUAL_TO = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: GREATER_THAN = 3 Difference: GREATER_THAN = 3 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: LESS_THAN = 4 Difference: LESS_THAN = 4 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: GREATER_THAN_OR_EQUAL_TO = 5 Difference: GREATER_THAN_OR_EQUAL_TO = 5 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: LESS_THAN_OR_EQUAL_TO = 6 Difference: LESS_THAN_OR_EQUAL_TO = 6 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: AND = 7 Difference: AND = 7 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: OR = 8 Difference: OR = 8 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: IN = 9 Difference: IN = 9 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: NOT_IN = 10 Difference: NOT_IN = 10 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: BEGIN_WRAP = 11 Difference: BEGIN_WRAP = 11 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: END_WRAP = 12 Difference: END_WRAP = 12 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: BETWEEN = 13 Difference: BETWEEN = 13 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: OperationType; API declaration: NOT_BETWEEN = 14 Difference: NOT_BETWEEN = 14 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: photoAccessHelper; API declaration: enum VideoMode Difference: enum VideoMode | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: VideoMode; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: VideoMode; API declaration: LOG_VIDEO = 1 Difference: LOG_VIDEO = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name: PhotoPickerComponent; API declaration: onMovingPhotoBadgeStateChanged?: MovingPhotoBadgeStateChangedCallback; Difference: onMovingPhotoBadgeStateChanged?: MovingPhotoBadgeStateChangedCallback; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export type MovingPhotoBadgeStateChangedCallback = (uri: string, state: photoAccessHelper.MovingPhotoBadgeStateType) => void; Difference: export type MovingPhotoBadgeStateChangedCallback = (uri: string, state: photoAccessHelper.MovingPhotoBadgeStateType) => void; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: PickerController; API declaration: updatePickerOptions(updateConfig: UpdatablePickerConfigs): Promise<void>; Difference: updatePickerOptions(updateConfig: UpdatablePickerConfigs): Promise<void>; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare class UpdatablePickerConfigs Difference: export declare class UpdatablePickerConfigs | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: mimeType?: photoAccessHelper.PhotoViewMIMETypes; Difference: mimeType?: photoAccessHelper.PhotoViewMIMETypes; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: mimeTypeFilter?: photoAccessHelper.MimeTypeFilter; Difference: mimeTypeFilter?: photoAccessHelper.MimeTypeFilter; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: maxSelectNumber?: number; Difference: maxSelectNumber?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: maxPhotoSelectNumber?: number; Difference: maxPhotoSelectNumber?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: maxVideoSelectNumber?: number; Difference: maxVideoSelectNumber?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: selectMode?: SelectMode; Difference: selectMode?: SelectMode; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: singleSelectionMode?: photoAccessHelper.SingleSelectionMode; Difference: singleSelectionMode?: photoAccessHelper.SingleSelectionMode; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: isRepeatSelectSupported?: boolean; Difference: isRepeatSelectSupported?: boolean; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: preselectedUris?: Array<string>; Difference: preselectedUris?: Array<string>; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: checkBoxColor?: string; Difference: checkBoxColor?: string; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: checkboxTextColor?: string; Difference: checkboxTextColor?: string; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: backgroundColor?: string; Difference: backgroundColor?: string; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: photoBrowserBackgroundColorMode?: PickerColorMode; Difference: photoBrowserBackgroundColorMode?: PickerColorMode; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: UpdatablePickerConfigs; API declaration: uiComponentColorMode?: PickerColorMode; Difference: uiComponentColorMode?: PickerColorMode; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: BaseItemInfo; API declaration: videoMode?: photoAccessHelper.VideoMode; Difference: videoMode?: photoAccessHelper.VideoMode; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: BaseItemInfo; API declaration: movingPhotoBadgeState?: photoAccessHelper.MovingPhotoBadgeStateType; Difference: movingPhotoBadgeState?: photoAccessHelper.MovingPhotoBadgeStateType; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API updated to support for atomic services | Class Name: PhotoAsset; API declaration: getThumbnail(callback: AsyncCallback<image.PixelMap>): void; Difference: NA | Class Name: PhotoAsset; API declaration: getThumbnail(callback: AsyncCallback<image.PixelMap>): void; Difference: atomicservice | api/@ohos.file.photoAccessHelper.d.ts |
| API updated to support for atomic services | Class Name: PhotoAsset; API declaration: getThumbnail(size: image.Size, callback: AsyncCallback<image.PixelMap>): void; Difference: NA | Class Name: PhotoAsset; API declaration: getThumbnail(size: image.Size, callback: AsyncCallback<image.PixelMap>): void; Difference: atomicservice | api/@ohos.file.photoAccessHelper.d.ts |
| API updated to support for atomic services | Class Name: PhotoAsset; API declaration: getThumbnail(size?: image.Size): Promise<image.PixelMap>; Difference: NA | Class Name: PhotoAsset; API declaration: getThumbnail(size?: image.Size): Promise<image.PixelMap>; Difference: atomicservice | api/@ohos.file.photoAccessHelper.d.ts |
| Export symbol modified | Class Name: global; API declaration: export type videoPlayStateChangedCallback = (state: VideoPlayerState) => void; Difference: export type videoPlayStateChangedCallback = (state: VideoPlayerState) => void; | Class Name: global; API declaration: export { photoAccessHelper, sendablePhotoAccessHelper, MovingPhotoView, MovingPhotoViewController, MovingPhotoViewAttribute, PhotoPickerComponent, PickerController, PickerOptions, DataType, BaseItemInfo, ItemInfo, PhotoBrowserInfo, AnimatorParams, MaxSelected, ItemType, ClickType, PickerOrientation, SelectMode, PickerColorMode, ReminderMode, MaxCountType, PhotoBrowserRange, AlbumPickerComponent, AlbumPickerOptions, AlbumInfo, EmptyAreaClickCallback, AlbumPickerController, RecentPhotoComponent, RecentPhotoCheckResultCallback, RecentPhotoClickCallback, RecentPhotoOptions, PhotoSource, PhotoBrowserUIElement, ItemsDeletedCallback, ExceedMaxSelectedCallback, CurrentAlbumDeletedCallback, videoPlayStateChangedCallback, MovingPhotoBadgeStateChangedCallback, UpdatablePickerConfigs }; Difference: export { photoAccessHelper, sendablePhotoAccessHelper, MovingPhotoView, MovingPhotoViewController, MovingPhotoViewAttribute, PhotoPickerComponent, PickerController, PickerOptions, DataType, BaseItemInfo, ItemInfo, PhotoBrowserInfo, AnimatorParams, MaxSelected, ItemType, ClickType, PickerOrientation, SelectMode, PickerColorMode, ReminderMode, MaxCountType, PhotoBrowserRange, AlbumPickerComponent, AlbumPickerOptions, AlbumInfo, EmptyAreaClickCallback, AlbumPickerController, RecentPhotoComponent, RecentPhotoCheckResultCallback, RecentPhotoClickCallback, RecentPhotoOptions, PhotoSource, PhotoBrowserUIElement, ItemsDeletedCallback, ExceedMaxSelectedCallback, CurrentAlbumDeletedCallback, videoPlayStateChangedCallback, MovingPhotoBadgeStateChangedCallback, UpdatablePickerConfigs }; | kits/@kit.MediaLibraryKit.d.ts |
