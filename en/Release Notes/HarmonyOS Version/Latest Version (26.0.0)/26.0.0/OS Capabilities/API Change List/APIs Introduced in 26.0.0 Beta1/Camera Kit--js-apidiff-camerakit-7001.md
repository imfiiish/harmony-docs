---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-camerakit-7001
fileName: js-apidiff-camerakit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Camera Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：CameraManager； API declaration：setTorchMode(mode: TorchMode): void; Difference：NA | Class Name：CameraManager； API declaration：setTorchMode(mode: TorchMode): void; Difference：7400101 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：Zoom； API declaration：setSmoothZoom(targetRatio: number, mode?: SmoothZoomMode): void; Difference：NA | Class Name：Zoom； API declaration：setSmoothZoom(targetRatio: number, mode?: SmoothZoomMode): void; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：ColorManagementQuery； API declaration：getSupportedColorSpaces(): Array<colorSpaceManager.ColorSpace>; Difference：NA | Class Name：ColorManagementQuery； API declaration：getSupportedColorSpaces(): Array<colorSpaceManager.ColorSpace>; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：AutoDeviceSwitchQuery； API declaration：isAutoDeviceSwitchSupported(): boolean; Difference：NA | Class Name：AutoDeviceSwitchQuery； API declaration：isAutoDeviceSwitchSupported(): boolean; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：Session； API declaration：addInput(cameraInput: CameraInput): void; Difference：NA | Class Name：Session； API declaration：addInput(cameraInput: CameraInput): void; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：Session； API declaration：removeInput(cameraInput: CameraInput): void; Difference：NA | Class Name：Session； API declaration：removeInput(cameraInput: CameraInput): void; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：Session； API declaration：addOutput(cameraOutput: CameraOutput): void; Difference：NA | Class Name：Session； API declaration：addOutput(cameraOutput: CameraOutput): void; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：Session； API declaration：removeOutput(cameraOutput: CameraOutput): void; Difference：NA | Class Name：Session； API declaration：removeOutput(cameraOutput: CameraOutput): void; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：SecureSession； API declaration：addSecureOutput(previewOutput: PreviewOutput): void; Difference：NA | Class Name：SecureSession； API declaration：addSecureOutput(previewOutput: PreviewOutput): void; Difference：7400103 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：PreviewOutput； API declaration：getPreviewRotation(displayRotation?: number): ImageRotation; Difference：NA | Class Name：PreviewOutput； API declaration：getPreviewRotation(displayRotation?: number): ImageRotation; Difference：7400101 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：PhotoOutput； API declaration：getPhotoRotation(deviceDegree?: number): ImageRotation; Difference：NA | Class Name：PhotoOutput； API declaration：getPhotoRotation(deviceDegree?: number): ImageRotation; Difference：7400101 | api/@ohos.multimedia.camera.d.ts |
| Error code added | Class Name：VideoOutput； API declaration：getVideoRotation(deviceDegree?: number): ImageRotation; Difference：NA | Class Name：VideoOutput； API declaration：getVideoRotation(deviceDegree?: number): ImageRotation; Difference：7400101 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：CameraManager； API declaration：isTorchLevelControlSupported(): boolean; Difference：isTorchLevelControlSupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：CameraManager； API declaration：setTorchModeOnWithLevel(torchLevel: number): void; Difference：setTorchModeOnWithLevel(torchLevel: number): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：CameraFormat； API declaration：CAMERA_FORMAT_DNG_XDRAW = 5 Difference：CAMERA_FORMAT_DNG_XDRAW = 5 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：enum ExposureState Difference：enum ExposureState | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：ExposureState； API declaration：EXPOSURE_STATE_SCAN = 0 Difference：EXPOSURE_STATE_SCAN = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：ExposureState； API declaration：EXPOSURE_STATE_CONVERGED = 1 Difference：EXPOSURE_STATE_CONVERGED = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutoExposure； API declaration：onExposureStateChange(callback: Callback<ExposureState>): void; Difference：onExposureStateChange(callback: Callback<ExposureState>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：AutoExposure； API declaration：offExposureStateChange(callback?: Callback<ExposureState>): void; Difference：offExposureStateChange(callback?: Callback<ExposureState>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：WhiteBalanceQuery； API declaration：getColorTintRange(): Array<number>; Difference：getColorTintRange(): Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：WhiteBalance； API declaration：setColorTint(colorTint: number): void; Difference：setColorTint(colorTint: number): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：WhiteBalance； API declaration：getColorTint(): number; Difference：getColorTint(): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface ZoomPointInfo Difference：interface ZoomPointInfo | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：ZoomPointInfo； API declaration：readonly zoomRatio: number; Difference：readonly zoomRatio: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：ZoomPointInfo； API declaration：readonly equivalentFocalLength: number; Difference：readonly equivalentFocalLength: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：ZoomQuery； API declaration：getZoomPointInfos(): Array<ZoomPointInfo>; Difference：getZoomPointInfos(): Array<ZoomPointInfo>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：ControlCenterEffectType； API declaration：COLOR_EFFECT = 3 Difference：COLOR_EFFECT = 3 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：VideoSession； API declaration：onExposureInfoChange(callback: Callback<ExposureInfo>): void; Difference：onExposureInfoChange(callback: Callback<ExposureInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：VideoSession； API declaration：offExposureInfoChange(callback?: Callback<ExposureInfo>): void; Difference：offExposureInfoChange(callback?: Callback<ExposureInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObjectType； API declaration：CAT_FACE = 2 Difference：CAT_FACE = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObjectType； API declaration：CAT_BODY = 3 Difference：CAT_BODY = 3 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObjectType； API declaration：DOG_FACE = 4 Difference：DOG_FACE = 4 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObjectType； API declaration：DOG_BODY = 5 Difference：DOG_BODY = 5 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataObjectType； API declaration：SALIENT_DETECTION = 6 Difference：SALIENT_DETECTION = 6 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：enum Emotion Difference：enum Emotion | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：Emotion； API declaration：NEUTRAL = 0 Difference：NEUTRAL = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：Emotion； API declaration：SADNESS = 1 Difference：SADNESS = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：Emotion； API declaration：SMILE = 2 Difference：SMILE = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：Emotion； API declaration：SURPRISE = 3 Difference：SURPRISE = 3 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataBasicFaceObject Difference：interface MetadataBasicFaceObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataBasicFaceObject； API declaration：readonly leftEyeBoundingBox?: Rect; Difference：readonly leftEyeBoundingBox?: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataBasicFaceObject； API declaration：readonly rightEyeBoundingBox?: Rect; Difference：readonly rightEyeBoundingBox?: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataBasicFaceObject； API declaration：readonly pitchAngle?: number; Difference：readonly pitchAngle?: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataBasicFaceObject； API declaration：readonly yawAngle?: number; Difference：readonly yawAngle?: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataBasicFaceObject； API declaration：readonly rollAngle?: number; Difference：readonly rollAngle?: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataFaceObject Difference：interface MetadataFaceObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataFaceObject； API declaration：readonly leftEyeBoundingBox: Rect; Difference：readonly leftEyeBoundingBox: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataFaceObject； API declaration：readonly rightEyeBoundingBox: Rect; Difference：readonly rightEyeBoundingBox: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataFaceObject； API declaration：readonly emotion: Emotion; Difference：readonly emotion: Emotion; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataFaceObject； API declaration：readonly emotionConfidence: number; Difference：readonly emotionConfidence: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataFaceObject； API declaration：readonly pitchAngle: number; Difference：readonly pitchAngle: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataFaceObject； API declaration：readonly yawAngle: number; Difference：readonly yawAngle: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataFaceObject； API declaration：readonly rollAngle: number; Difference：readonly rollAngle: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataHumanBodyObject Difference：interface MetadataHumanBodyObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataCatFaceObject Difference：interface MetadataCatFaceObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataCatFaceObject； API declaration：readonly leftEyeBoundingBox: Rect; Difference：readonly leftEyeBoundingBox: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataCatFaceObject； API declaration：readonly rightEyeBoundingBox: Rect; Difference：readonly rightEyeBoundingBox: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataCatBodyObject Difference：interface MetadataCatBodyObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataDogFaceObject Difference：interface MetadataDogFaceObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataDogFaceObject； API declaration：readonly leftEyeBoundingBox: Rect; Difference：readonly leftEyeBoundingBox: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：MetadataDogFaceObject； API declaration：readonly rightEyeBoundingBox: Rect; Difference：readonly rightEyeBoundingBox: Rect; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataDogBodyObject Difference：interface MetadataDogBodyObject | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name：camera； API declaration：interface MetadataSalientDetectionObject Difference：interface MetadataSalientDetectionObject | api/@ohos.multimedia.camera.d.ts |
