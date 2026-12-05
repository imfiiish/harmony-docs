---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-camerakit-510
fileName: js-apidiff-camerakit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:11"
---
# Camera Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: CameraManager; API declaration: setTorchMode(mode: TorchMode): void; Difference: 7400101 | Class Name: CameraManager; API declaration: setTorchMode(mode: TorchMode): void; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: Zoom; API declaration: setSmoothZoom(targetRatio: number, mode?: SmoothZoomMode): void; Difference: 7400103 | Class Name: Zoom; API declaration: setSmoothZoom(targetRatio: number, mode?: SmoothZoomMode): void; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: ColorManagementQuery; API declaration: getSupportedColorSpaces(): Array<colorSpaceManager.ColorSpace>; Difference: 7400103 | Class Name: ColorManagementQuery; API declaration: getSupportedColorSpaces(): Array<colorSpaceManager.ColorSpace>; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: AutoDeviceSwitchQuery; API declaration: isAutoDeviceSwitchSupported(): boolean; Difference: 7400103 | Class Name: AutoDeviceSwitchQuery; API declaration: isAutoDeviceSwitchSupported(): boolean; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: Session; API declaration: addInput(cameraInput: CameraInput): void; Difference: 7400103 | Class Name: Session; API declaration: addInput(cameraInput: CameraInput): void; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: Session; API declaration: removeInput(cameraInput: CameraInput): void; Difference: 7400103 | Class Name: Session; API declaration: removeInput(cameraInput: CameraInput): void; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: Session; API declaration: addOutput(cameraOutput: CameraOutput): void; Difference: 7400103 | Class Name: Session; API declaration: addOutput(cameraOutput: CameraOutput): void; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: Session; API declaration: removeOutput(cameraOutput: CameraOutput): void; Difference: 7400103 | Class Name: Session; API declaration: removeOutput(cameraOutput: CameraOutput): void; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| Error code deleted | Class Name: SecureSession; API declaration: addSecureOutput(previewOutput: PreviewOutput): void; Difference: 7400103 | Class Name: SecureSession; API declaration: addSecureOutput(previewOutput: PreviewOutput): void; Difference: NA | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: enum CameraConcurrentType Difference: enum CameraConcurrentType | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraConcurrentType; API declaration: CAMERA_LIMITED_CAPABILITY = 0 Difference: CAMERA_LIMITED_CAPABILITY = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraConcurrentType; API declaration: CAMERA_FULL_CAPABILITY = 1 Difference: CAMERA_FULL_CAPABILITY = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface CameraConcurrentInfo Difference: interface CameraConcurrentInfo | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraConcurrentInfo; API declaration: readonly device: CameraDevice; Difference: readonly device: CameraDevice; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraConcurrentInfo; API declaration: readonly type: CameraConcurrentType; Difference: readonly type: CameraConcurrentType; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraConcurrentInfo; API declaration: readonly modes: Array<SceneMode>; Difference: readonly modes: Array<SceneMode>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraConcurrentInfo; API declaration: readonly outputCapabilities: Array<CameraOutputCapability>; Difference: readonly outputCapabilities: Array<CameraOutputCapability>; | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: camera; API declaration: enum HostDeviceType Difference: 10 | Class Name: camera; API declaration: enum HostDeviceType Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: HostDeviceType; API declaration: UNKNOWN_TYPE = 0 Difference: 10 | Class Name: HostDeviceType; API declaration: UNKNOWN_TYPE = 0 Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: HostDeviceType; API declaration: PHONE = 0x0E Difference: 10 | Class Name: HostDeviceType; API declaration: PHONE = 0x0E Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: HostDeviceType; API declaration: TABLET = 0x11 Difference: 10 | Class Name: HostDeviceType; API declaration: TABLET = 0x11 Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: CameraDevice; API declaration: readonly hostDeviceName: string; Difference: 10 | Class Name: CameraDevice; API declaration: readonly hostDeviceName: string; Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: CameraDevice; API declaration: readonly hostDeviceType: HostDeviceType; Difference: 10 | Class Name: CameraDevice; API declaration: readonly hostDeviceType: HostDeviceType; Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: VideoOutput; API declaration: isMirrorSupported(): boolean; Difference: 12 | Class Name: VideoOutput; API declaration: isMirrorSupported(): boolean; Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Initial version changed | Class Name: VideoOutput; API declaration: enableMirror(enabled: boolean): void; Difference: 12 | Class Name: VideoOutput; API declaration: enableMirror(enabled: boolean): void; Difference: 15 | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: CameraManager; API declaration: getCameraDevice(position: CameraPosition, type: CameraType): CameraDevice; Difference: getCameraDevice(position: CameraPosition, type: CameraType): CameraDevice; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: CameraManager; API declaration: getCameraConcurrentInfos(cameras: Array<CameraDevice>): Array<CameraConcurrentInfo>; Difference: getCameraConcurrentInfos(cameras: Array<CameraDevice>): Array<CameraConcurrentInfo>; | api/@ohos.multimedia.camera.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: CameraInput; API declaration: open(): Promise<void>; Difference: open(): Promise<void>; | Class Name: CameraInput; API declaration: open(type: CameraConcurrentType): Promise<void>; Difference: open(type: CameraConcurrentType): Promise<void>; | api/@ohos.multimedia.camera.d.ts |
