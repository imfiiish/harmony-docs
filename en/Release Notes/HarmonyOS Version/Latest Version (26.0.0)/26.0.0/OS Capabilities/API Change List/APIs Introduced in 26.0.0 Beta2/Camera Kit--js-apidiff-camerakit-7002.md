---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-camerakit-7002
fileName: js-apidiff-camerakit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Camera Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：CameraDevice； API declaration：readonly automotiveCameraPosition?: AutomotiveCameraPosition; Difference：readonly automotiveCameraPosition?: AutomotiveCameraPosition; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：FocusQuery； API declaration：isLockFocusTrackingSupported(): boolean; Difference：isLockFocusTrackingSupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：Focus； API declaration：lockFocusTracking(focusPoint: Point): void; Difference：lockFocusTracking(focusPoint: Point): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：Focus； API declaration：unlockFocusTracking(): void; Difference：unlockFocusTracking(): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：PreviewOutput； API declaration：isLogViewAssistSupported(): boolean; Difference：isLogViewAssistSupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：PreviewOutput； API declaration：setLogViewAssistEnable(enable: boolean): void; Difference：setLogViewAssistEnable(enable: boolean): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：PhotoCaptureSetting； API declaration：compressionQuality?: number; Difference：compressionQuality?: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：PhotoOutput； API declaration：isAutoExtendedGainmapDeliverySupported(): boolean; Difference：isAutoExtendedGainmapDeliverySupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：PhotoOutput； API declaration：enableAutoExtendedGainmapDelivery(enabled: boolean): void; Difference：enableAutoExtendedGainmapDelivery(enabled: boolean): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObjectType； API declaration：BAR_CODE_DETECTION = 7 Difference：BAR_CODE_DETECTION = 7 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObjectType； API declaration：BASIC_FACE_DETECTION = 8 Difference：BASIC_FACE_DETECTION = 8 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObject； API declaration：readonly isLockFocusTracked?: boolean; Difference：readonly isLockFocusTracked?: boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataBarcodeObject Difference：interface MetadataBarcodeObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataOutput； API declaration：isLockMetadataObjectTrackingSupported(): boolean; Difference：isLockMetadataObjectTrackingSupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataOutput； API declaration：lockMetadataObjectTracking(point: Point): void; Difference：lockMetadataObjectTracking(point: Point): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataOutput； API declaration：unlockMetadataObjectTracking(): void; Difference：unlockMetadataObjectTracking(): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：enum AutomotiveCameraPosition Difference：enum AutomotiveCameraPosition | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_OTHER = 0 Difference：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_OTHER = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_FRONT = 1 Difference：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_FRONT = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_REAR = 2 Difference：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_REAR = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_LEFT = 3 Difference：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_LEFT = 3 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_RIGHT = 4 Difference：AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_RIGHT = 4 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_OTHER = 5 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_OTHER = 5 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_LEFT = 6 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_LEFT = 6 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_CENTER = 7 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_CENTER = 7 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_RIGHT = 8 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_RIGHT = 8 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_LEFT = 9 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_LEFT = 9 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_CENTER = 10 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_CENTER = 10 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_RIGHT = 11 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_RIGHT = 11 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_LEFT = 12 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_LEFT = 12 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_CENTER = 13 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_CENTER = 13 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutomotiveCameraPosition； API declaration：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_RIGHT = 14 Difference：AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_RIGHT = 14 | api/@ohos.multimedia.camera.d.ts |
