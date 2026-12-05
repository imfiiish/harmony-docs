---
title: "AR Engine"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arengine-510
fileName: js-apidiff-arengine-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:10"
---
# AR Engine

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace arEngine Difference: declare namespace arEngine | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARAddAugmentedImageReason Difference: enum ARAddAugmentedImageReason | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageReason; API declaration: NONE = 0 Difference: NONE = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageReason; API declaration: SIZE_NOT_MATCH = 1 Difference: SIZE_NOT_MATCH = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageReason; API declaration: LIGHT_ANOMALY = 2 Difference: LIGHT_ANOMALY = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageReason; API declaration: FEATURE_LIMIT = 3 Difference: FEATURE_LIMIT = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageReason; API declaration: OTHER = 4 Difference: OTHER = 4 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: type Distortion = [ number, number, number, number, number ]; Difference: type Distortion = [ number, number, number, number, number ]; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARSemanticPlaneLabel Difference: enum ARSemanticPlaneLabel | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: UNKNOWN = 0 Difference: UNKNOWN = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: WALL = 1 Difference: WALL = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: FLOOR = 2 Difference: FLOOR = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: SEAT = 3 Difference: SEAT = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: TABLE = 4 Difference: TABLE = 4 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: CEILING = 5 Difference: CEILING = 5 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: DOOR = 6 Difference: DOOR = 6 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: WINDOW = 7 Difference: WINDOW = 7 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: BED = 8 Difference: BED = 8 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARType Difference: enum ARType | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARType; API declaration: WORLD = 0x01 Difference: WORLD = 0x01 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARType; API declaration: IMAGE = 0x80 Difference: IMAGE = 0x80 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARPlaneFindingMode Difference: enum ARPlaneFindingMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneFindingMode; API declaration: DISABLED = 0 Difference: DISABLED = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneFindingMode; API declaration: HORIZONTAL = 1 Difference: HORIZONTAL = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneFindingMode; API declaration: VERTICAL = 2 Difference: VERTICAL = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneFindingMode; API declaration: HORIZONTAL_AND_VERTICAL = 3 Difference: HORIZONTAL_AND_VERTICAL = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARSemanticMode Difference: enum ARSemanticMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticMode; API declaration: NONE = 0 Difference: NONE = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticMode; API declaration: PLANE = 1 Difference: PLANE = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARFocusMode Difference: enum ARFocusMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFocusMode; API declaration: FIXED = 0 Difference: FIXED = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFocusMode; API declaration: AUTO = 1 Difference: AUTO = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARPoseType Difference: enum ARPoseType | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPoseType; API declaration: IDENTITY = 0 Difference: IDENTITY = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPoseType; API declaration: ROTATE_90 = 1 Difference: ROTATE_90 = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPoseType; API declaration: ROTATE_180 = 2 Difference: ROTATE_180 = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPoseType; API declaration: ROTATE_270 = 3 Difference: ROTATE_270 = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARPlaneType Difference: enum ARPlaneType | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneType; API declaration: FACING_HORIZONTAL_UPWARD = 0 Difference: FACING_HORIZONTAL_UPWARD = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneType; API declaration: FACING_HORIZONTAL_DOWNWARD = 1 Difference: FACING_HORIZONTAL_DOWNWARD = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneType; API declaration: FACING_VERTICAL = 2 Difference: FACING_VERTICAL = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneType; API declaration: FACING_INVALID = 3 Difference: FACING_INVALID = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARImageFormat Difference: enum ARImageFormat | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImageFormat; API declaration: UNKNOWN = 0 Difference: UNKNOWN = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImageFormat; API declaration: YUV_420_888 = 2 Difference: YUV_420_888 = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImageFormat; API declaration: Y_8 = 3 Difference: Y_8 = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImageFormat; API declaration: Y_16 = 4 Difference: Y_16 = 4 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARDepthMode Difference: enum ARDepthMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARDepthMode; API declaration: DISABLED = 0 Difference: DISABLED = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARDepthMode; API declaration: AUTOMATIC = 1 Difference: AUTOMATIC = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARTrackableType Difference: enum ARTrackableType | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackableType; API declaration: BASE = 0x41520100 Difference: BASE = 0x41520100 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackableType; API declaration: PLANE = 0x41520101 Difference: PLANE = 0x41520101 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackableType; API declaration: POINT = 0x41520102 Difference: POINT = 0x41520102 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackableType; API declaration: AUGMENTED_IMAGE = 0x41520104 Difference: AUGMENTED_IMAGE = 0x41520104 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackableType; API declaration: INVALID = 0 Difference: INVALID = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARAddAugmentedImageMode Difference: enum ARAddAugmentedImageMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageMode; API declaration: NORMAL = 0 Difference: NORMAL = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageMode; API declaration: UPDATE = 1 Difference: UPDATE = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARMeshMode Difference: enum ARMeshMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARMeshMode; API declaration: DISABLED = 0 Difference: DISABLED = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARMeshMode; API declaration: ENABLE = 1 Difference: ENABLE = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARTrackingState Difference: enum ARTrackingState | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackingState; API declaration: TRACKING = 0 Difference: TRACKING = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackingState; API declaration: PAUSED = 1 Difference: PAUSED = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackingState; API declaration: STOPPED = 2 Difference: STOPPED = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARTrackingStateReason Difference: enum ARTrackingStateReason | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackingStateReason; API declaration: NONE = 0 Difference: NONE = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackingStateReason; API declaration: EXCESSIVE_MOTION = 1 Difference: EXCESSIVE_MOTION = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackingStateReason; API declaration: INSUFFICIENT_FEATURES = 2 Difference: INSUFFICIENT_FEATURES = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARPowerMode Difference: enum ARPowerMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPowerMode; API declaration: NORMAL = 0 Difference: NORMAL = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPowerMode; API declaration: POWER_SAVING = 1 Difference: POWER_SAVING = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPowerMode; API declaration: PERFORMANCE_FIRST = 2 Difference: PERFORMANCE_FIRST = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPowerMode; API declaration: BOOST = 3 Difference: BOOST = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPowerMode; API declaration: ULTRA_POWER_SAVING = 11 Difference: ULTRA_POWER_SAVING = 11 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARPointOrientationMode Difference: enum ARPointOrientationMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPointOrientationMode; API declaration: INITIALIZED_TO_IDENTITY = 0 Difference: INITIALIZED_TO_IDENTITY = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPointOrientationMode; API declaration: ESTIMATED_SURFACE_NORMAL = 1 Difference: ESTIMATED_SURFACE_NORMAL = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARPoseMode Difference: enum ARPoseMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPoseMode; API declaration: GRAVITY = 0 Difference: GRAVITY = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPoseMode; API declaration: GRAVITY_AND_HEADING = 1 Difference: GRAVITY_AND_HEADING = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARSession Difference: interface ARSession | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: getFrame(): ARFrame; Difference: getFrame(): ARFrame; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: createAnchor(pose: ARPose): ARAnchor; Difference: createAnchor(pose: ARPose): ARAnchor; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: detachAnchor(anchor: ARAnchor): void; Difference: detachAnchor(anchor: ARAnchor): void; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: getAllAnchors(): Array<ARAnchor>; Difference: getAllAnchors(): Array<ARAnchor>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: getAllTrackables(type: ARTrackableType): Array<ARTrackable>; Difference: getAllTrackables(type: ARTrackableType): Array<ARTrackable>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: openFlash(): Promise<boolean>; Difference: openFlash(): Promise<boolean>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: closeFlash(): Promise<boolean>; Difference: closeFlash(): Promise<boolean>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSession; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARFrame Difference: class ARFrame | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: readonly timestamp: number; Difference: readonly timestamp: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: readonly pointCloud: ARPointCloud; Difference: readonly pointCloud: ARPointCloud; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: getCamera(): ARCamera; Difference: getCamera(): ARCamera; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: getUpdatedTrackables(type: ARTrackableType): Array<ARTrackable>; Difference: getUpdatedTrackables(type: ARTrackableType): Array<ARTrackable>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: hitTest(x: number, y: number): Array<ARHitResult>; Difference: hitTest(x: number, y: number): Array<ARHitResult>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: acquireSceneMesh(): ARSceneMesh; Difference: acquireSceneMesh(): ARSceneMesh; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: acquireDepthImage16Bits(): ARImage; Difference: acquireDepthImage16Bits(): ARImage; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: acquireDepthConfidenceImage(): ARImage; Difference: acquireDepthConfidenceImage(): ARImage; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARAnchor Difference: class ARAnchor | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnchor; API declaration: readonly id: number; Difference: readonly id: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnchor; API declaration: readonly trackingState: ARTrackingState; Difference: readonly trackingState: ARTrackingState; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnchor; API declaration: getPose(): ARPose; Difference: getPose(): ARPose; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnchor; API declaration: detach(): void; Difference: detach(): void; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnchor; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARPlaneAnchor Difference: class ARPlaneAnchor | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlaneAnchor; API declaration: getPlane(): ARPlane; Difference: getPlane(): ARPlane; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARCameraIntrinsics Difference: interface ARCameraIntrinsics | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCameraIntrinsics; API declaration: readonly fx: number; Difference: readonly fx: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCameraIntrinsics; API declaration: readonly fy: number; Difference: readonly fy: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCameraIntrinsics; API declaration: readonly cx: number; Difference: readonly cx: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCameraIntrinsics; API declaration: readonly cy: number; Difference: readonly cy: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCameraIntrinsics; API declaration: readonly distortion: Distortion; Difference: readonly distortion: Distortion; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARCamera Difference: class ARCamera | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCamera; API declaration: readonly state: ARTrackingState; Difference: readonly state: ARTrackingState; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCamera; API declaration: readonly stateReason: ARTrackingStateReason; Difference: readonly stateReason: ARTrackingStateReason; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCamera; API declaration: readonly viewMatrix: Matrix4; Difference: readonly viewMatrix: Matrix4; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCamera; API declaration: getPose(): ARPose; Difference: getPose(): ARPose; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCamera; API declaration: getDisplayOrientedPose(): ARPose; Difference: getDisplayOrientedPose(): ARPose; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCamera; API declaration: getProjectionMatrix(near: number, far: number): Matrix4; Difference: getProjectionMatrix(near: number, far: number): Matrix4; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCamera; API declaration: getImageIntrinsics(): ARCameraIntrinsics; Difference: getImageIntrinsics(): ARCameraIntrinsics; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARImage Difference: class ARImage | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImage; API declaration: readonly format: ARImageFormat; Difference: readonly format: ARImageFormat; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImage; API declaration: readonly width: number; Difference: readonly width: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImage; API declaration: readonly height: number; Difference: readonly height: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImage; API declaration: readonly imageTimestamp: number; Difference: readonly imageTimestamp: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImage; API declaration: readonly planes: Array<ImageComponent>; Difference: readonly planes: Array<ImageComponent>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARImage; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ImageComponent Difference: interface ImageComponent | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ImageComponent; API declaration: readonly rowStride: number; Difference: readonly rowStride: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ImageComponent; API declaration: readonly pixelStride: number; Difference: readonly pixelStride: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ImageComponent; API declaration: readonly buffer: ArrayBuffer; Difference: readonly buffer: ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARConfig Difference: interface ARConfig | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: type: ARType; Difference: type: ARType; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: planeFindingMode?: ARPlaneFindingMode; Difference: planeFindingMode?: ARPlaneFindingMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: powerMode?: ARPowerMode; Difference: powerMode?: ARPowerMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: focusMode?: ARFocusMode; Difference: focusMode?: ARFocusMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: semanticMode?: ARSemanticMode; Difference: semanticMode?: ARSemanticMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: maxMapSize?: number; Difference: maxMapSize?: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: poseMode?: ARPoseMode; Difference: poseMode?: ARPoseMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: depthMode?: ARDepthMode; Difference: depthMode?: ARDepthMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: meshMode?: ARMeshMode; Difference: meshMode?: ARMeshMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: addAugmentedImageMode?: ARAddAugmentedImageMode; Difference: addAugmentedImageMode?: ARAddAugmentedImageMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARTrackable Difference: class ARTrackable | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackable; API declaration: readonly type: ARTrackableType; Difference: readonly type: ARTrackableType; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackable; API declaration: readonly state: ARTrackingState; Difference: readonly state: ARTrackingState; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackable; API declaration: getPose(): ARPose; Difference: getPose(): ARPose; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackable; API declaration: getAnchors(): Array<ARAnchor>; Difference: getAnchors(): Array<ARAnchor>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackable; API declaration: createAnchor(pose: ARPose): ARAnchor; Difference: createAnchor(pose: ARPose): ARAnchor; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackable; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARPlane Difference: class ARPlane | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: planeType: ARPlaneType; Difference: planeType: ARPlaneType; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: extendX: number; Difference: extendX: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: extendZ: number; Difference: extendZ: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: label: ARSemanticPlaneLabel; Difference: label: ARSemanticPlaneLabel; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: getPolygonXZ(): ArrayBuffer; Difference: getPolygonXZ(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: getSubsumedBy(): ARPlane; Difference: getSubsumedBy(): ARPlane; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: isPoseInExtents(pose: ARPose): boolean; Difference: isPoseInExtents(pose: ARPose): boolean; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPlane; API declaration: isPoseInPolygon(pose: ARPose): boolean; Difference: isPoseInPolygon(pose: ARPose): boolean; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARPointCloud Difference: interface ARPointCloud | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPointCloud; API declaration: readonly timestamp: number; Difference: readonly timestamp: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPointCloud; API declaration: readonly points: Array<number>; Difference: readonly points: Array<number>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARSceneMesh Difference: class ARSceneMesh | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSceneMesh; API declaration: readonly verticesSize: number; Difference: readonly verticesSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSceneMesh; API declaration: readonly triangleIndicesSize: number; Difference: readonly triangleIndicesSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSceneMesh; API declaration: getVertices(): ArrayBuffer; Difference: getVertices(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSceneMesh; API declaration: getVertexNormals(): ArrayBuffer; Difference: getVertexNormals(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSceneMesh; API declaration: getTriangleIndices(): ArrayBuffer; Difference: getTriangleIndices(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSceneMesh; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARHitResult Difference: class ARHitResult | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARHitResult; API declaration: readonly distance: number; Difference: readonly distance: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARHitResult; API declaration: getHitPose(): ARPose; Difference: getHitPose(): ARPose; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARHitResult; API declaration: getTrackable(): ARTrackable; Difference: getTrackable(): ARTrackable; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARHitResult; API declaration: createAnchor(): ARAnchor; Difference: createAnchor(): ARAnchor; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARHitResult; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARPose Difference: class ARPose | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPose; API declaration: readonly rotation: Quaternion; Difference: readonly rotation: Quaternion; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPose; API declaration: readonly translation: Vec3; Difference: readonly translation: Vec3; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPose; API declaration: getMatrix(): Matrix4; Difference: getMatrix(): Matrix4; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPose; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: function createARPose(rotation: Quaternion, translation: Vec3): ARPose; Difference: function createARPose(rotation: Quaternion, translation: Vec3): ARPose; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARPoint Difference: class ARPoint | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARPoint; API declaration: readonly orientationMode: ARPointOrientationMode; Difference: readonly orientationMode: ARPointOrientationMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARAugmentedImage Difference: class ARAugmentedImage | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImage; API declaration: readonly extendX: number; Difference: readonly extendX: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImage; API declaration: readonly extendZ: number; Difference: readonly extendZ: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImage; API declaration: readonly index: number; Difference: readonly index: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImage; API declaration: readonly name: string; Difference: readonly name: string; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARAugmentedImageDatabase Difference: interface ARAugmentedImageDatabase | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: deserialize(buffer: ArrayBuffer): Promise<void>; Difference: deserialize(buffer: ArrayBuffer): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: serialize(): Promise<ArrayBuffer>; Difference: serialize(): Promise<ArrayBuffer>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: addImage(name: string, pixelMap: image.PixelMap, widthInMeters: number): Promise<ARAddAugmentedImageResult>; Difference: addImage(name: string, pixelMap: image.PixelMap, widthInMeters: number): Promise<ARAddAugmentedImageResult>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: getImageCount(): number; Difference: getImageCount(): number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: getCapacity(): number; Difference: getCapacity(): number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: getImageAddMode(): ARAddAugmentedImageMode; Difference: getImageAddMode(): ARAddAugmentedImageMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: setImageAddMode(mode: ARAddAugmentedImageMode): void; Difference: setImageAddMode(mode: ARAddAugmentedImageMode): void; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAugmentedImageDatabase; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: function createARAugmentedImageDatabase(): Promise<ARAugmentedImageDatabase>; Difference: function createARAugmentedImageDatabase(): Promise<ARAugmentedImageDatabase>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARAddAugmentedImageResult Difference: interface ARAddAugmentedImageResult | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageResult; API declaration: index: number; Difference: index: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageResult; API declaration: state: number; Difference: state: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAddAugmentedImageResult; API declaration: stateReason: ARAddAugmentedImageReason; Difference: stateReason: ARAddAugmentedImageReason; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: global; API declaration: export declare namespace arViewController Difference: export declare namespace arViewController | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: arViewController; API declaration: class ARViewContext Difference: class ARViewContext | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: init(): Promise<void>; Difference: init(): Promise<void>; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: pause(): void; Difference: pause(): void; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: destroy(): Promise<void>; Difference: destroy(): Promise<void>; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: resume(): void; Difference: resume(): void; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: arViewController; API declaration: abstract class ARViewCallback Difference: abstract class ARViewCallback | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewCallback; API declaration: abstract onFrameUpdate(ctx: ARViewContext, sysBootTs: number): void; Difference: abstract onFrameUpdate(ctx: ARViewContext, sysBootTs: number): void; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewCallback; API declaration: abstract onAnchorAdd(ctx: ARViewContext, node: Node, anchor: arEngine.ARAnchor): void; Difference: abstract onAnchorAdd(ctx: ARViewContext, node: Node, anchor: arEngine.ARAnchor): void; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewCallback; API declaration: abstract onAnchorUpdate(ctx: ARViewContext, node: Node, anchor: arEngine.ARAnchor): void; Difference: abstract onAnchorUpdate(ctx: ARViewContext, node: Node, anchor: arEngine.ARAnchor): void; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: global; API declaration: export declare struct ARView Difference: export declare struct ARView | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARView; API declaration: @Require @State context: arViewController.ARViewContext; Difference: @Require @State context: arViewController.ARViewContext; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARView; API declaration: build(): void; Difference: build(): void; | api/@hms.core.ar.arview.d.ets |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.ar.arengine.d.ts Difference: AREngine | api/@hms.core.ar.arengine.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.ar.arview.d.ets Difference: AREngine | api/@hms.core.ar.arview.d.ets |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: kits@kit.AREngine.d.ts Difference: AREngine | kits/@kit.AREngine.d.ts |
