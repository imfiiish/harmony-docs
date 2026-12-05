---
title: "ArkGraphics 3D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics3d-7001
fileName: js-apidiff-arkgraphics3d-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# ArkGraphics 3D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：RenderResourceFactory； API declaration：createImageStream(params: SceneResourceParameters): Promise<ImageStream>; Difference：createImageStream(params: SceneResourceParameters): Promise<ImageStream>; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name：global； API declaration：export declare abstract class SoftShadowConfig Difference：export declare abstract class SoftShadowConfig | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name：SoftShadowConfig； API declaration：get shadowAlgorithmType(): ShadowAlgorithmType; Difference：get shadowAlgorithmType(): ShadowAlgorithmType; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name：global； API declaration：export declare class PCFConfig Difference：export declare class PCFConfig | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name：PCFConfig； API declaration：get shadowSampleRadius(): number \| undefined; Difference：get shadowSampleRadius(): number \| undefined; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name：PCFConfig； API declaration：get shadowSampleCount(): number \| undefined; Difference：get shadowSampleCount(): number \| undefined; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name：RenderConfiguration； API declaration：softShadowConfig?: SoftShadowConfig; Difference：softShadowConfig?: SoftShadowConfig; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name：global； API declaration：export interface ImageStream Difference：export interface ImageStream | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name：ImageStream； API declaration：readonly surfaceId: string; Difference：readonly surfaceId: string; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name：global； API declaration：export enum ShadowAlgorithmType Difference：export enum ShadowAlgorithmType | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name：ShadowAlgorithmType； API declaration：PCF = 0 Difference：PCF = 0 | api/graphics3d/SceneTypes.d.ts |
