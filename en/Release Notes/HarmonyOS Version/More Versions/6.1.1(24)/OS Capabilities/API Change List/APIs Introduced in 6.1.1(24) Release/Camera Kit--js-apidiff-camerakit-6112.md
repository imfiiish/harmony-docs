---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-camerakit-6112
fileName: js-apidiff-camerakit-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:10"
---
# Camera Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: camera; API declaration: enum SensorColorFilterArrangement Difference: enum SensorColorFilterArrangement | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SensorColorFilterArrangement; API declaration: BGGR = 0 Difference: BGGR = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SensorColorFilterArrangement; API declaration: GBRG = 1 Difference: GBRG = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SensorColorFilterArrangement; API declaration: GRBG = 2 Difference: GRBG = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SensorColorFilterArrangement; API declaration: RGGB = 3 Difference: RGGB = 3 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly lensEquivalentFocalLength?: Array<number>; Difference: readonly lensEquivalentFocalLength?: Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly isLogicalCamera?: boolean; Difference: readonly isLogicalCamera?: boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly constituentCameraDevices?: Array<CameraDevice>; Difference: readonly constituentCameraDevices?: Array<CameraDevice>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly lensFocalLength?: number; Difference: readonly lensFocalLength?: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly minimumFocusDistance?: number; Difference: readonly minimumFocusDistance?: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly lensDistortion?: Array<number>; Difference: readonly lensDistortion?: Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly lensIntrinsicCalibration?: Array<number>; Difference: readonly lensIntrinsicCalibration?: Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly sensorPhysicalSize?: Array<number>; Difference: readonly sensorPhysicalSize?: Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly sensorPixelArraySize?: Array<number>; Difference: readonly sensorPixelArraySize?: Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraDevice; API declaration: readonly sensorColorFilterArrangement?: SensorColorFilterArrangement; Difference: readonly sensorColorFilterArrangement?: SensorColorFilterArrangement; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: CameraFormat; API declaration: CAMERA_FORMAT_DNG = 4 Difference: CAMERA_FORMAT_DNG = 4 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: Flash; API declaration: onFlashStateChange(callback: Callback<FlashState>): void; Difference: onFlashStateChange(callback: Callback<FlashState>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: Flash; API declaration: offFlashStateChange(callback?: Callback<FlashState>): void; Difference: offFlashStateChange(callback?: Callback<FlashState>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: enum FlashState Difference: enum FlashState | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: FlashState; API declaration: FLASH_STATE_UNAVAILABLE = 0 Difference: FLASH_STATE_UNAVAILABLE = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: FlashState; API declaration: FLASH_STATE_READY = 1 Difference: FLASH_STATE_READY = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: FlashState; API declaration: FLASH_STATE_FLASHING = 2 Difference: FLASH_STATE_FLASHING = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ExposureMode; API declaration: EXPOSURE_MODE_MANUAL = 3 Difference: EXPOSURE_MODE_MANUAL = 3 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: enum ExposureMeteringMode Difference: enum ExposureMeteringMode | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ExposureMeteringMode; API declaration: MATRIX = 0 Difference: MATRIX = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ExposureMeteringMode; API declaration: CENTER = 1 Difference: CENTER = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ExposureMeteringMode; API declaration: SPOT = 2 Difference: SPOT = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: AutoExposureQuery; API declaration: isExposureMeteringModeSupported(aeMeteringMode: ExposureMeteringMode): boolean; Difference: isExposureMeteringModeSupported(aeMeteringMode: ExposureMeteringMode): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: AutoExposure; API declaration: getExposureMeteringMode(): ExposureMeteringMode; Difference: getExposureMeteringMode(): ExposureMeteringMode; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: AutoExposure; API declaration: setExposureMeteringMode(aeMeteringMode: ExposureMeteringMode): void; Difference: setExposureMeteringMode(aeMeteringMode: ExposureMeteringMode): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ManualFocusQuery Difference: interface ManualFocusQuery | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualFocusQuery; API declaration: isFocusDistanceSupported(): boolean; Difference: isFocusDistanceSupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ManualFocus Difference: interface ManualFocus | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualFocus; API declaration: getFocusDistance(): number; Difference: getFocusDistance(): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualFocus; API declaration: setFocusDistance(distance: number): void; Difference: setFocusDistance(distance: number): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ManualIsoQuery Difference: interface ManualIsoQuery | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualIsoQuery; API declaration: getSupportedIsoRange(): number[]; Difference: getSupportedIsoRange(): number[]; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ManualIso Difference: interface ManualIso | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualIso; API declaration: getIso(): number; Difference: getIso(): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualIso; API declaration: setIso(iso: number): void; Difference: setIso(iso: number): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ZoomQuery; API declaration: getRAWCaptureZoomRatioRange(): Array<number>; Difference: getRAWCaptureZoomRatioRange(): Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenterEffectType; API declaration: AUTO_FRAMING = 2 Difference: AUTO_FRAMING = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhotoSession; API declaration: onIsoInfoChange(callback: Callback<IsoInfo>): void; Difference: onIsoInfoChange(callback: Callback<IsoInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhotoSession; API declaration: offIsoInfoChange(callback?: Callback<IsoInfo>): void; Difference: offIsoInfoChange(callback?: Callback<IsoInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhotoSession; API declaration: onExposureInfoChange(callback: Callback<ExposureInfo>): void; Difference: onExposureInfoChange(callback: Callback<ExposureInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhotoSession; API declaration: offExposureInfoChange(callback?: Callback<ExposureInfo>): void; Difference: offExposureInfoChange(callback?: Callback<ExposureInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ZoomRange Difference: interface ZoomRange | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ZoomRange; API declaration: readonly min: number; Difference: readonly min: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ZoomRange; API declaration: readonly max: number; Difference: readonly max: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface PhysicalAperture Difference: interface PhysicalAperture | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhysicalAperture; API declaration: zoomRange: ZoomRange; Difference: zoomRange: ZoomRange; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: PhysicalAperture; API declaration: apertures: Array<number>; Difference: apertures: Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ApertureQuery Difference: interface ApertureQuery | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ApertureQuery; API declaration: getSupportedPhysicalApertures(): Array<PhysicalAperture>; Difference: getSupportedPhysicalApertures(): Array<PhysicalAperture>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface Aperture Difference: interface Aperture | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: Aperture; API declaration: getPhysicalAperture(): number; Difference: getPhysicalAperture(): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: Aperture; API declaration: setPhysicalAperture(aperture: number): void; Difference: setPhysicalAperture(aperture: number): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ManualExposureQuery Difference: interface ManualExposureQuery | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualExposureQuery; API declaration: getSupportedExposureDurationRange(): Array<number>; Difference: getSupportedExposureDurationRange(): Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualExposureQuery; API declaration: getExposureBiasStep(): number; Difference: getExposureBiasStep(): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ManualExposure Difference: interface ManualExposure | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualExposure; API declaration: getExposureDuration(): number; Difference: getExposureDuration(): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ManualExposure; API declaration: setExposureDuration(exposureDuration: number): void; Difference: setExposureDuration(exposureDuration: number): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ExposureInfo Difference: interface ExposureInfo | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ExposureInfo; API declaration: readonly exposureTime?: number; Difference: readonly exposureTime?: number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: enum OISMode Difference: enum OISMode | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISMode; API declaration: OFF = 0 Difference: OFF = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISMode; API declaration: AUTO = 1 Difference: AUTO = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISMode; API declaration: CUSTOM = 2 Difference: CUSTOM = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: enum OISAxes Difference: enum OISAxes | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISAxes; API declaration: PITCH = 0 Difference: PITCH = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISAxes; API declaration: YAW = 1 Difference: YAW = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface OISQuery Difference: interface OISQuery | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISQuery; API declaration: isOISModeSupported(mode: OISMode): boolean; Difference: isOISModeSupported(mode: OISMode): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISQuery; API declaration: getSupportedOISBiasRange(oisAxis: OISAxes): Array<number>; Difference: getSupportedOISBiasRange(oisAxis: OISAxes): Array<number>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISQuery; API declaration: getSupportedOISBiasStep(oisAxis: OISAxes): number; Difference: getSupportedOISBiasStep(oisAxis: OISAxes): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISQuery; API declaration: getCurrentOISMode(): OISMode; Difference: getCurrentOISMode(): OISMode; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OISQuery; API declaration: getCurrentCustomOISBias(oisAxis: OISAxes): number; Difference: getCurrentCustomOISBias(oisAxis: OISAxes): number; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface OIS Difference: interface OIS | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OIS; API declaration: setOISMode(mode: OISMode): void; Difference: setOISMode(mode: OISMode): void; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: OIS; API declaration: setOISModeCustom(pitch: number, yaw: number): void; Difference: setOISModeCustom(pitch: number, yaw: number): void; | api/@ohos.multimedia.camera.d.ts |
