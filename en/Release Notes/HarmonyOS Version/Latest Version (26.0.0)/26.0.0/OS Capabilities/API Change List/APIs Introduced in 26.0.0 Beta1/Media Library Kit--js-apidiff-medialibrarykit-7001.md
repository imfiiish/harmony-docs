---
title: "Media Library Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-medialibrarykit-7001
fileName: js-apidiff-medialibrarykit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Media Library Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：PickerController； API declaration：completed(): Promise<CompletedResult>; Difference：completed(): Promise<CompletedResult>; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name：PickerOptions； API declaration：contextRecoveryInfo?: photoAccessHelper.ContextRecoveryInfo; Difference：contextRecoveryInfo?: photoAccessHelper.ContextRecoveryInfo; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name：global； API declaration：export declare class CompletedResult Difference：export declare class CompletedResult | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name：CompletedResult； API declaration：photoUris: Array<string>; Difference：photoUris: Array<string>; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name：CompletedResult； API declaration：contextRecoveryInfo: photoAccessHelper.ContextRecoveryInfo; Difference：contextRecoveryInfo: photoAccessHelper.ContextRecoveryInfo; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name：CompletedResult； API declaration：movingPhotoBadgeStates: Array<photoAccessHelper.MovingPhotoBadgeStateType>; Difference：movingPhotoBadgeStates: Array<photoAccessHelper.MovingPhotoBadgeStateType>; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name：PhotoKeys； API declaration：LOCAL_ASSET_SIZE = 'local_asset_size' Difference：LOCAL_ASSET_SIZE = 'local_asset_size' | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PhotoAccessHelper； API declaration：onMediaLibraryAvailability(callback: Callback<MediaLibraryAvailability>): void; Difference：onMediaLibraryAvailability(callback: Callback<MediaLibraryAvailability>): void; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PhotoAccessHelper； API declaration：offMediaLibraryAvailability(callback?: Callback<MediaLibraryAvailability>): void; Difference：offMediaLibraryAvailability(callback?: Callback<MediaLibraryAvailability>): void; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PhotoAccessHelper； API declaration：checkPhotoUrisReadPermission(uris: string[]): Promise<Map<string, MediaAssetPermissionState>>; Difference：checkPhotoUrisReadPermission(uris: string[]): Promise<Map<string, MediaAssetPermissionState>>; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：BaseSelectOptions； API declaration：preferredCompatibleMode?: PreferredCompatibleMode; Difference：preferredCompatibleMode?: PreferredCompatibleMode; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PhotoSelectOptions； API declaration：isSelectionNumberVisible?: boolean; Difference：isSelectionNumberVisible?: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PhotoSelectOptions； API declaration：isSelectionOrderAdjustable?: boolean; Difference：isSelectionOrderAdjustable?: boolean; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：AssetCompatibleCapability； API declaration：supportedMimeType?: Array<string>; Difference：supportedMimeType?: Array<string>; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：photoAccessHelper； API declaration：enum PreferredCompatibleMode Difference：enum PreferredCompatibleMode | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PreferredCompatibleMode； API declaration：DEFAULT = 0 Difference：DEFAULT = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PreferredCompatibleMode； API declaration：CURRENT = 1 Difference：CURRENT = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：PreferredCompatibleMode； API declaration：COMPATIBLE = 2 Difference：COMPATIBLE = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：photoAccessHelper； API declaration：enum MediaAssetPermissionState Difference：enum MediaAssetPermissionState | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：MediaAssetPermissionState； API declaration：URI_FORMAT_ERROR = 0 Difference：URI_FORMAT_ERROR = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：MediaAssetPermissionState； API declaration：FILE_NOT_EXIST = 1 Difference：FILE_NOT_EXIST = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：MediaAssetPermissionState； API declaration：READ_PERMISSION = 2 Difference：READ_PERMISSION = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：MediaAssetPermissionState； API declaration：NO_READ_PERMISSION = 3 Difference：NO_READ_PERMISSION = 3 | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：photoAccessHelper； API declaration：interface MediaLibraryAvailability Difference：interface MediaLibraryAvailability | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：MediaLibraryAvailability； API declaration：availabilityStatus: AvailabilityStatus; Difference：availabilityStatus: AvailabilityStatus; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：MediaLibraryAvailability； API declaration：unavailabilityReason: string; Difference：unavailabilityReason: string; | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：photoAccessHelper； API declaration：enum AvailabilityStatus Difference：enum AvailabilityStatus | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：AvailabilityStatus； API declaration：AVAILABLE = 'available' Difference：AVAILABLE = 'available' | api/@ohos.file.photoAccessHelper.d.ts |
| API added | NA | Class Name：AvailabilityStatus； API declaration：UNAVAILABLE = 'unavailable' Difference：UNAVAILABLE = 'unavailable' | api/@ohos.file.photoAccessHelper.d.ts |
