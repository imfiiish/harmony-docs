---
title: "ArkGraphics 3D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics3d-6011
fileName: js-apidiff-arkgraphics3d-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkGraphics 3D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export interface CameraParameters Difference: export interface CameraParameters | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: CameraParameters; API declaration: renderingPipeline?: RenderingPipelineType; Difference: renderingPipeline?: RenderingPipelineType; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: global; API declaration: export interface EffectParameters Difference: export interface EffectParameters | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: EffectParameters; API declaration: effectId: string; Difference: effectId: string; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: NodeType; API declaration: CUSTOM = 255 Difference: CUSTOM = 255 | api/graphics3d/SceneNodes.d.ts |
| API added | NA | Class Name: SceneResourceType; API declaration: EFFECT = 9 Difference: EFFECT = 9 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface Effect Difference: export interface Effect | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Effect; API declaration: enabled: boolean; Difference: enabled: boolean; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Effect; API declaration: readonly effectId: string; Difference: readonly effectId: string; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export enum RenderingPipelineType Difference: export enum RenderingPipelineType | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: RenderingPipelineType; API declaration: FORWARD_LIGHTWEIGHT = 0 Difference: FORWARD_LIGHTWEIGHT = 0 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: RenderingPipelineType; API declaration: FORWARD = 1 Difference: FORWARD = 1 | api/graphics3d/SceneTypes.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SceneResourceFactory; API declaration: createEffect(params: EffectParameters): Promise<Effect>; Difference: createEffect(params: EffectParameters): Promise<Effect>; | api/graphics3d/Scene.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Camera; API declaration: renderingPipeline?: RenderingPipelineType; Difference: renderingPipeline?: RenderingPipelineType; | api/graphics3d/SceneNodes.d.ts |
| Mandatory property added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Camera; API declaration: readonly effects: Container<Effect>; Difference: readonly effects: Container<Effect>; | api/graphics3d/SceneNodes.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: SceneResourceFactory; API declaration: createCamera(params: SceneNodeParameters): Promise<Camera>; Difference: createCamera(params: SceneNodeParameters): Promise<Camera>; | Class Name: SceneResourceFactory; API declaration: createCamera(params: SceneNodeParameters, cameraParams: CameraParameters): Promise<Camera>; Difference: createCamera(params: SceneNodeParameters, cameraParams: CameraParameters): Promise<Camera>; | api/graphics3d/Scene.d.ts |
