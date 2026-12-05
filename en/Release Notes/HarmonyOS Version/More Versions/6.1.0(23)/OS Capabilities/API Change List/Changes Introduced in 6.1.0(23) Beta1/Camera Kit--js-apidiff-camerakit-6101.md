---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-camerakit-6101
fileName: js-apidiff-camerakit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:11"
---
# Camera Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API model switched | Class Name: PreviewOutput; API declaration: getPreviewRotation(displayRotation: number): ImageRotation; Difference: NA | Class Name: PreviewOutput; API declaration: getPreviewRotation(displayRotation?: number): ImageRotation; Difference: stagemodelonly | api/@ohos.multimedia.camera.d.ts |
| API model switched | Class Name: PhotoOutput; API declaration: getPhotoRotation(deviceDegree: number): ImageRotation; Difference: NA | Class Name: PhotoOutput; API declaration: getPhotoRotation(deviceDegree?: number): ImageRotation; Difference: stagemodelonly | api/@ohos.multimedia.camera.d.ts |
| API model switched | Class Name: VideoOutput; API declaration: getVideoRotation(deviceDegree: number): ImageRotation; Difference: NA | Class Name: VideoOutput; API declaration: getVideoRotation(deviceDegree?: number): ImageRotation; Difference: stagemodelonly | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: PreviewOutput; API declaration: getPreviewRotation(displayRotation: number): ImageRotation; Difference: 7400101 | Class Name: PreviewOutput; API declaration: getPreviewRotation(displayRotation?: number): ImageRotation; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: PhotoOutput; API declaration: getPhotoRotation(deviceDegree: number): ImageRotation; Difference: 7400101 | Class Name: PhotoOutput; API declaration: getPhotoRotation(deviceDegree?: number): ImageRotation; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: VideoOutput; API declaration: getVideoRotation(deviceDegree: number): ImageRotation; Difference: 7400101 | Class Name: VideoOutput; API declaration: getVideoRotation(deviceDegree?: number): ImageRotation; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Function changed | Class Name: PreviewOutput; API declaration: getPreviewRotation(displayRotation: number): ImageRotation; Difference: displayRotation: number | Class Name: PreviewOutput; API declaration: getPreviewRotation(displayRotation?: number): ImageRotation; Difference: displayRotation?: number | api/@ohos.multimedia.camera.d.ts |
| Function changed | Class Name: PhotoOutput; API declaration: getPhotoRotation(deviceDegree: number): ImageRotation; Difference: deviceDegree: number | Class Name: PhotoOutput; API declaration: getPhotoRotation(deviceDegree?: number): ImageRotation; Difference: deviceDegree?: number | api/@ohos.multimedia.camera.d.ts |
| Function changed | Class Name: VideoOutput; API declaration: getVideoRotation(deviceDegree: number): ImageRotation; Difference: deviceDegree: number | Class Name: VideoOutput; API declaration: getVideoRotation(deviceDegree?: number): ImageRotation; Difference: deviceDegree?: number | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraManager; API declaration: getSupportedFullOutputCapability(camera: CameraDevice, mode: SceneMode): CameraOutputCapability; Difference: getSupportedFullOutputCapability(camera: CameraDevice, mode: SceneMode): CameraOutputCapability; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraManager; API declaration: getCameraDevices(position: CameraPosition, types: Array<CameraType>, connectType: ConnectionType): Array<CameraDevice>; Difference: getCameraDevices(position: CameraPosition, types: Array<CameraType>, connectType: ConnectionType): Array<CameraDevice>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraInput; API declaration: on(type: 'cameraOcclusionDetection', callback: AsyncCallback<CameraOcclusionDetectionResult>): void; Difference: on(type: 'cameraOcclusionDetection', callback: AsyncCallback<CameraOcclusionDetectionResult>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraInput; API declaration: off(type: 'cameraOcclusionDetection', callback?: AsyncCallback<CameraOcclusionDetectionResult>): void; Difference: off(type: 'cameraOcclusionDetection', callback?: AsyncCallback<CameraOcclusionDetectionResult>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PreconfigType; API declaration: PRECONFIG_HIGH_QUALITY_PHOTOSESSION_BT2020 = 4 Difference: PRECONFIG_HIGH_QUALITY_PHOTOSESSION_BT2020 = 4 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PreviewOutput; API declaration: isBandwidthCompressionSupported(): boolean; Difference: isBandwidthCompressionSupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PreviewOutput; API declaration: enableBandwidthCompression(enabled: boolean): void; Difference: enableBandwidthCompression(enabled: boolean): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: type ImageType = image.Image \| image.Picture; Difference: type ImageType = image.Image \| image.Picture; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface CapturePhoto Difference: interface CapturePhoto | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CapturePhoto; API declaration: main: ImageType; Difference: main: ImageType; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CapturePhoto; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhotoOutput; API declaration: onCapturePhotoAvailable(callback: Callback<CapturePhoto>): void; Difference: onCapturePhotoAvailable(callback: Callback<CapturePhoto>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhotoOutput; API declaration: offCapturePhotoAvailable(callback?: Callback<CapturePhoto>): void; Difference: offCapturePhotoAvailable(callback?: Callback<CapturePhoto>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: MetadataObjectType; API declaration: HUMAN_BODY = 1 Difference: HUMAN_BODY = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface CameraOcclusionDetectionResult Difference: interface CameraOcclusionDetectionResult | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraOcclusionDetectionResult; API declaration: readonly isCameraOccluded: boolean; Difference: readonly isCameraOccluded: boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraOcclusionDetectionResult; API declaration: readonly isCameraLensDirty: boolean; Difference: readonly isCameraLensDirty: boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: MetadataOutput; API declaration: addMetadataObjectTypes(types: Array<MetadataObjectType>): void; Difference: addMetadataObjectTypes(types: Array<MetadataObjectType>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: MetadataOutput; API declaration: removeMetadataObjectTypes(types: Array<MetadataObjectType>): void; Difference: removeMetadataObjectTypes(types: Array<MetadataObjectType>): void; | api/@ohos.multimedia.camera.d.ts |
