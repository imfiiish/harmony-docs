---
title: "AR Engine"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arengine-6001
fileName: js-apidiff-arengine-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:09"
---
# AR Engine

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: arEngine; API declaration: enum ARSemanticDenseMode Difference: enum ARSemanticDenseMode | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseMode; API declaration: DISABLED = 0 Difference: DISABLED = 0 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseMode; API declaration: NORMAL = 1 Difference: NORMAL = 1 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseMode; API declaration: CUBE_VOLUME = 2 Difference: CUBE_VOLUME = 2 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseMode; API declaration: CUBE_SPACE = 3 Difference: CUBE_SPACE = 3 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: PLANE_SPACE = 9 Difference: PLANE_SPACE = 9 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: CUBE_VOLUME = 10 Difference: CUBE_VOLUME = 10 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticPlaneLabel; API declaration: CUBE_SPACE = 11 Difference: CUBE_SPACE = 11 | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARSemanticDensePointData Difference: interface ARSemanticDensePointData | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDensePointData; API declaration: readonly id: ArrayBuffer; Difference: readonly id: ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDensePointData; API declaration: readonly position: ArrayBuffer; Difference: readonly position: ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDensePointData; API declaration: readonly color: ArrayBuffer; Difference: readonly color: ArrayBuffer; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: interface ARSemanticDenseCubeData Difference: interface ARSemanticDenseCubeData | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseCubeData; API declaration: readonly id: number; Difference: readonly id: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseCubeData; API declaration: readonly vertexSize: number; Difference: readonly vertexSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseCubeData; API declaration: readonly vertexData: Array<number>; Difference: readonly vertexData: Array<number>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseCubeData; API declaration: readonly confidence: number; Difference: readonly confidence: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseCubeData; API declaration: readonly label: ARSemanticPlaneLabel; Difference: readonly label: ARSemanticPlaneLabel; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: arEngine; API declaration: class ARSemanticDenseData Difference: class ARSemanticDenseData | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseData; API declaration: readonly timestamp: number; Difference: readonly timestamp: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseData; API declaration: readonly pointDataSize: number; Difference: readonly pointDataSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseData; API declaration: readonly cubeDataSize: number; Difference: readonly cubeDataSize: number; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseData; API declaration: acquirePointData(): ARSemanticDensePointData; Difference: acquirePointData(): ARSemanticDensePointData; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseData; API declaration: acquireCubeData(): Array<ARSemanticDenseCubeData>; Difference: acquireCubeData(): Array<ARSemanticDenseCubeData>; | api/@hms.core.ar.arengine.d.ts |
| API added | NA | Class Name: ARSemanticDenseData; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/@hms.core.ar.arengine.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: ARFrame; API declaration: acquireSemanticDense(): ARSemanticDenseData; Difference: acquireSemanticDense(): ARSemanticDenseData; | api/@hms.core.ar.arengine.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ARConfig; API declaration: semanticDenseMode?: ARSemanticDenseMode; Difference: semanticDenseMode?: ARSemanticDenseMode; | api/@hms.core.ar.arengine.d.ts |
