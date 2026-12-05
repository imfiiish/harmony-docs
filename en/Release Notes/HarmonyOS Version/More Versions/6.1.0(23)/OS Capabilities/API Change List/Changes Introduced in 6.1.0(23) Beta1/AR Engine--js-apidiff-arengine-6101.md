---
title: "AR Engine"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arengine-6101
fileName: js-apidiff-arengine-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:10"
---
# AR Engine

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: ARType; API declaration: BODY = 0x02 Difference: BODY = 0x02 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARType; API declaration: FACE = 0x10 Difference: FACE = 0x10 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARTrackableType; API declaration: FACE = 0x50000002 Difference: FACE = 0x50000002 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFrame; API declaration: acquireBodySkeleton(): Array<ARBody>; Difference: acquireBodySkeleton(): Array<ARBody>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARFaceAnchor Difference: class ARFaceAnchor | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFaceAnchor; API declaration: getFace(): ARFace; Difference: getFace(): ARFace; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: cameraLensFacing?: ARCameraLensFacing; Difference: cameraLensFacing?: ARCameraLensFacing; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: multiFaceMode?: ARMultiFaceMode; Difference: multiFaceMode?: ARMultiFaceMode; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARConfig; API declaration: maxDetectedBodyNum?: number; Difference: maxDetectedBodyNum?: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARFeatureType Difference: enum ARFeatureType | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_SLAM = 0 Difference: ARENGINE_FEATURE_TYPE_SLAM = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_DEPTH = 1 Difference: ARENGINE_FEATURE_TYPE_DEPTH = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_MESH = 2 Difference: ARENGINE_FEATURE_TYPE_MESH = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_IMAGE = 3 Difference: ARENGINE_FEATURE_TYPE_IMAGE = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_SEMANTIC_DENSE = 4 Difference: ARENGINE_FEATURE_TYPE_SEMANTIC_DENSE = 4 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_SEMANTIC = 5 Difference: ARENGINE_FEATURE_TYPE_SEMANTIC = 5 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_FACE = 6 Difference: ARENGINE_FEATURE_TYPE_FACE = 6 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFeatureType; API declaration: ARENGINE_FEATURE_TYPE_BODY = 7 Difference: ARENGINE_FEATURE_TYPE_BODY = 7 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARBlendShapeType Difference: enum ARBlendShapeType | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_BLINK_LEFT = 0 Difference: EYE_BLINK_LEFT = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_DOWN_LEFT = 1 Difference: EYE_LOOK_DOWN_LEFT = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_IN_LEFT = 2 Difference: EYE_LOOK_IN_LEFT = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_OUT_LEFT = 3 Difference: EYE_LOOK_OUT_LEFT = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_UP_LEFT = 4 Difference: EYE_LOOK_UP_LEFT = 4 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_SQUINT_LEFT = 5 Difference: EYE_SQUINT_LEFT = 5 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_WIDE_LEFT = 6 Difference: EYE_WIDE_LEFT = 6 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_BLINK_RIGHT = 7 Difference: EYE_BLINK_RIGHT = 7 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_DOWN_RIGHT = 8 Difference: EYE_LOOK_DOWN_RIGHT = 8 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_IN_RIGHT = 9 Difference: EYE_LOOK_IN_RIGHT = 9 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_OUT_RIGHT = 10 Difference: EYE_LOOK_OUT_RIGHT = 10 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_LOOK_UP_RIGHT = 11 Difference: EYE_LOOK_UP_RIGHT = 11 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_SQUINT_RIGHT = 12 Difference: EYE_SQUINT_RIGHT = 12 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: EYE_WIDE_RIGHT = 13 Difference: EYE_WIDE_RIGHT = 13 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: JAW_FORWARD = 14 Difference: JAW_FORWARD = 14 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: JAW_LEFT = 15 Difference: JAW_LEFT = 15 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: JAW_RIGHT = 16 Difference: JAW_RIGHT = 16 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: JAW_OPEN = 17 Difference: JAW_OPEN = 17 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_FUNNEL = 18 Difference: MOUTH_FUNNEL = 18 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_PUCKER = 19 Difference: MOUTH_PUCKER = 19 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_LEFT = 20 Difference: MOUTH_LEFT = 20 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_RIGHT = 21 Difference: MOUTH_RIGHT = 21 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_SMILE_LEFT = 22 Difference: MOUTH_SMILE_LEFT = 22 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_SMILE_RIGHT = 23 Difference: MOUTH_SMILE_RIGHT = 23 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_FROWN_LEFT = 24 Difference: MOUTH_FROWN_LEFT = 24 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_FROWN_RIGHT = 25 Difference: MOUTH_FROWN_RIGHT = 25 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_DIMPLE_LEFT = 26 Difference: MOUTH_DIMPLE_LEFT = 26 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_DIMPLE_RIGHT = 27 Difference: MOUTH_DIMPLE_RIGHT = 27 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_STRETCH_LEFT = 28 Difference: MOUTH_STRETCH_LEFT = 28 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_STRETCH_RIGHT = 29 Difference: MOUTH_STRETCH_RIGHT = 29 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_ROLL_LOWER = 30 Difference: MOUTH_ROLL_LOWER = 30 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_ROLL_UPPER = 31 Difference: MOUTH_ROLL_UPPER = 31 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_SHRUG_LOWER = 32 Difference: MOUTH_SHRUG_LOWER = 32 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_SHRUG_UPPER = 33 Difference: MOUTH_SHRUG_UPPER = 33 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_UPPER_UP = 34 Difference: MOUTH_UPPER_UP = 34 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_LOWER_DOWN = 35 Difference: MOUTH_LOWER_DOWN = 35 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: MOUTH_LOWER_OUT = 36 Difference: MOUTH_LOWER_OUT = 36 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: BROW_DOWN_LEFT = 37 Difference: BROW_DOWN_LEFT = 37 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: BROW_DOWN_RIGHT = 38 Difference: BROW_DOWN_RIGHT = 38 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: BROW_INNER_UP = 39 Difference: BROW_INNER_UP = 39 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: BROW_OUTER_UP_LEFT = 40 Difference: BROW_OUTER_UP_LEFT = 40 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: BROW_OUTER_UP_RIGHT = 41 Difference: BROW_OUTER_UP_RIGHT = 41 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: CHEEK_PUFF = 42 Difference: CHEEK_PUFF = 42 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: CHEEK_SQUINT_LEFT = 43 Difference: CHEEK_SQUINT_LEFT = 43 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: CHEEK_SQUINT_RIGHT = 44 Difference: CHEEK_SQUINT_RIGHT = 44 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: FROWN_NOSE_MOUTH_UP = 45 Difference: FROWN_NOSE_MOUTH_UP = 45 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_IN = 46 Difference: TONGUE_IN = 46 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_OUT_SLIGHT = 47 Difference: TONGUE_OUT_SLIGHT = 47 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_LEFT = 48 Difference: TONGUE_LEFT = 48 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_RIGHT = 49 Difference: TONGUE_RIGHT = 49 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_UP = 50 Difference: TONGUE_UP = 50 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_DOWN = 51 Difference: TONGUE_DOWN = 51 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_LEFT_UP = 52 Difference: TONGUE_LEFT_UP = 52 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_LEFT_DOWN = 53 Difference: TONGUE_LEFT_DOWN = 53 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_RIGHT_UP = 54 Difference: TONGUE_RIGHT_UP = 54 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: TONGUE_RIGHT_DOWN = 55 Difference: TONGUE_RIGHT_DOWN = 55 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: LEFT_EYEBALL_LEFT = 56 Difference: LEFT_EYEBALL_LEFT = 56 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: LEFT_EYEBALL_RIGHT = 57 Difference: LEFT_EYEBALL_RIGHT = 57 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: LEFT_EYEBALL_UP = 58 Difference: LEFT_EYEBALL_UP = 58 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: LEFT_EYEBALL_DOWN = 59 Difference: LEFT_EYEBALL_DOWN = 59 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: RIGHT_EYEBALL_LEFT = 60 Difference: RIGHT_EYEBALL_LEFT = 60 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: RIGHT_EYEBALL_RIGHT = 61 Difference: RIGHT_EYEBALL_RIGHT = 61 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: RIGHT_EYEBALL_UP = 62 Difference: RIGHT_EYEBALL_UP = 62 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapeType; API declaration: RIGHT_EYEBALL_DOWN = 63 Difference: RIGHT_EYEBALL_DOWN = 63 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARAnimojiTriangleLabel Difference: enum ARAnimojiTriangleLabel | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_NON_FACE = -1 Difference: LABEL_NON_FACE = -1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_FACE_OTHER = 0 Difference: LABEL_FACE_OTHER = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_LOWER_LIP = 1 Difference: LABEL_LOWER_LIP = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_UPPER_LIP = 2 Difference: LABEL_UPPER_LIP = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_LEFT_EYE = 3 Difference: LABEL_LEFT_EYE = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_RIGHT_EYE = 4 Difference: LABEL_RIGHT_EYE = 4 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_LEFT_BROW = 5 Difference: LABEL_LEFT_BROW = 5 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_RIGHT_BROW = 6 Difference: LABEL_RIGHT_BROW = 6 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_BROW_CENTER = 7 Difference: LABEL_BROW_CENTER = 7 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARAnimojiTriangleLabel; API declaration: LABEL_NOSE = 8 Difference: LABEL_NOSE = 8 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARCameraLensFacing Difference: enum ARCameraLensFacing | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCameraLensFacing; API declaration: REAR = 0 Difference: REAR = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARCameraLensFacing; API declaration: FRONT = 1 Difference: FRONT = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARMultiFaceMode Difference: enum ARMultiFaceMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARMultiFaceMode; API declaration: MULTIFACE_DISABLE = 0x300 Difference: MULTIFACE_DISABLE = 0x300 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARMultiFaceMode; API declaration: MULTIFACE_ENABLE = 0x800 Difference: MULTIFACE_ENABLE = 0x800 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARFace Difference: class ARFace | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFace; API declaration: getGeometry(): ARGeometry; Difference: getGeometry(): ARGeometry; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFace; API declaration: getBlendShapes(): ARBlendShapes; Difference: getBlendShapes(): ARBlendShapes; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARFace; API declaration: getLandmark(): ARLandmark; Difference: getLandmark(): ARLandmark; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARGeometry Difference: class ARGeometry | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: readonly verticesSize: number; Difference: readonly verticesSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: readonly triangleIndicesCount: number; Difference: readonly triangleIndicesCount: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: readonly texCoordSize: number; Difference: readonly texCoordSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: readonly indicesSize: number; Difference: readonly indicesSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: readonly triangleLabelsSize: number; Difference: readonly triangleLabelsSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: getVertices(): ArrayBuffer; Difference: getVertices(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: getTexCoord(): ArrayBuffer; Difference: getTexCoord(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: getIndices(): ArrayBuffer; Difference: getIndices(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: getTriangleLabels(): ArrayBuffer; Difference: getTriangleLabels(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARGeometry; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARBlendShapes Difference: class ARBlendShapes | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapes; API declaration: readonly count: number; Difference: readonly count: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapes; API declaration: getData(): ArrayBuffer; Difference: getData(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapes; API declaration: getTypes(): Array<ARBlendShapeType>; Difference: getTypes(): Array<ARBlendShapeType>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBlendShapes; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARLandmark Difference: class ARLandmark | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARLandmark; API declaration: readonly count: number; Difference: readonly count: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARLandmark; API declaration: getVertices2D(): ArrayBuffer; Difference: getVertices2D(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARLandmark; API declaration: getVertices3D(): ArrayBuffer; Difference: getVertices3D(): ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARLandmark; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: enum ARBodyLandmarkType Difference: enum ARBodyLandmarkType | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: NECK = 1 Difference: NECK = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_SHOULDER = 2 Difference: RIGHT_SHOULDER = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_ELBOW = 3 Difference: RIGHT_ELBOW = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_WRIST = 4 Difference: RIGHT_WRIST = 4 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_SHOULDER = 5 Difference: LEFT_SHOULDER = 5 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_ELBOW = 6 Difference: LEFT_ELBOW = 6 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_WRIST = 7 Difference: LEFT_WRIST = 7 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_HIP = 8 Difference: RIGHT_HIP = 8 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_KNEE = 9 Difference: RIGHT_KNEE = 9 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_ANKLE = 10 Difference: RIGHT_ANKLE = 10 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_HIP = 11 Difference: LEFT_HIP = 11 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_KNEE = 12 Difference: LEFT_KNEE = 12 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_ANKLE = 13 Difference: LEFT_ANKLE = 13 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: MID_HIP = 14 Difference: MID_HIP = 14 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_EAR = 15 Difference: RIGHT_EAR = 15 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: RIGHT_EYE = 16 Difference: RIGHT_EYE = 16 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: NOSE = 17 Difference: NOSE = 17 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_EYE = 18 Difference: LEFT_EYE = 18 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: LEFT_EAR = 19 Difference: LEFT_EAR = 19 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmarkType; API declaration: SPINE = 20 Difference: SPINE = 20 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARBodyLandmark2D Difference: interface ARBodyLandmark2D | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmark2D; API declaration: x: number; Difference: x: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmark2D; API declaration: y: number; Difference: y: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmark2D; API declaration: confidence: number; Difference: confidence: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmark2D; API declaration: type: ARBodyLandmarkType; Difference: type: ARBodyLandmarkType; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBodyLandmark2D; API declaration: isValid: boolean; Difference: isValid: boolean; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARBody Difference: class ARBody | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBody; API declaration: readonly trackId: number; Difference: readonly trackId: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBody; API declaration: readonly timeStamp: number; Difference: readonly timeStamp: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARBody; API declaration: getLandmarks2D(): Array<ARBodyLandmark2D>; Difference: getLandmarks2D(): Array<ARBodyLandmark2D>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arViewController; API declaration: enum LandmarkType Difference: enum LandmarkType | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: LandmarkType; API declaration: LEFT_EYE = 0 Difference: LEFT_EYE = 0 | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: LandmarkType; API declaration: LEFT_SIDE_OF_MOUTH = 1 Difference: LEFT_SIDE_OF_MOUTH = 1 | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: LandmarkType; API declaration: RIGHT_EYE = 2 Difference: RIGHT_EYE = 2 | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: LandmarkType; API declaration: RIGHT_SIDE_OF_MOUTH = 3 Difference: RIGHT_SIDE_OF_MOUTH = 3 | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: LandmarkType; API declaration: TIP_OF_NOSE = 4 Difference: TIP_OF_NOSE = 4 | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: LandmarkType; API declaration: CENTER_OF_FACE = 5 Difference: CENTER_OF_FACE = 5 | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: loadAsset(resourcePath: ResourceStr, landmark: LandmarkType): Promise<void>; Difference: loadAsset(resourcePath: ResourceStr, landmark: LandmarkType): Promise<void>; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: removeAsset(landmark: LandmarkType): Promise<void>; Difference: removeAsset(landmark: LandmarkType): Promise<void>; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: clearResource(): Promise<void>; Difference: clearResource(): Promise<void>; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: setBlendShapeWeight(node: Node, type: arEngine.ARBlendShapeType, weight: number): boolean; Difference: setBlendShapeWeight(node: Node, type: arEngine.ARBlendShapeType, weight: number): boolean; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: getBlendShapeWeight(node: Node, type: arEngine.ARBlendShapeType): number \| null; Difference: getBlendShapeWeight(node: Node, type: arEngine.ARBlendShapeType): number \| null; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: ARViewContext; API declaration: transformPose(position: Vec3, rotation: Quaternion): arEngine.ARPose \| null; Difference: transformPose(position: Vec3, rotation: Quaternion): arEngine.ARPose \| null; | api/@hms.core.ar.arview.d.ets |
| API added | NA | Class Name: arViewController; API declaration: function isARTypeSupported(type: arEngine.ARFeatureType): boolean; Difference: function isARTypeSupported(type: arEngine.ARFeatureType): boolean; | api/@hms.core.ar.arview.d.ets |
