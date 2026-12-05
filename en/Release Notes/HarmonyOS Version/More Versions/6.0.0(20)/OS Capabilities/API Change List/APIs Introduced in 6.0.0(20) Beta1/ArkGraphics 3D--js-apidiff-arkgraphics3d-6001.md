---
title: "ArkGraphics 3D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics3d-6001
fileName: js-apidiff-arkgraphics3d-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkGraphics 3D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export interface RaycastResult Difference: export interface RaycastResult | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RaycastResult; API declaration: node: Node; Difference: node: Node; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RaycastResult; API declaration: centerDistance: number; Difference: centerDistance: number; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RaycastResult; API declaration: hitPosition: Position3; Difference: hitPosition: Position3; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: global; API declaration: export interface RaycastParameters Difference: export interface RaycastParameters | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RaycastParameters; API declaration: rootNode?: Node; Difference: rootNode?: Node; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: global; API declaration: export interface RenderResourceFactory Difference: export interface RenderResourceFactory | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RenderResourceFactory; API declaration: createSampler(params: SceneResourceParameters): Promise<Sampler>; Difference: createSampler(params: SceneResourceParameters): Promise<Sampler>; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: global; API declaration: export interface SceneComponent Difference: export interface SceneComponent | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: SceneComponent; API declaration: name: string; Difference: name: string; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: SceneComponent; API declaration: readonly property: Record<string, string \| number \| Vec2 \| Vec3 \| Vec4 \| SceneResource \| boolean \| number[] \| string[] \| SceneResource[] \| Vec2[] \| Vec3[] \| Vec4[] \| null \| undefined>; Difference: readonly property: Record<string, string \| number \| Vec2 \| Vec3 \| Vec4 \| SceneResource \| boolean \| number[] \| string[] \| SceneResource[] \| Vec2[] \| Vec3[] \| Vec4[] \| null \| undefined>; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: global; API declaration: export interface RenderContext Difference: export interface RenderContext | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RenderContext; API declaration: getRenderResourceFactory(): RenderResourceFactory; Difference: getRenderResourceFactory(): RenderResourceFactory; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RenderContext; API declaration: loadPlugin(name: string): Promise<boolean>; Difference: loadPlugin(name: string): Promise<boolean>; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: MaterialType; API declaration: METALLIC_ROUGHNESS = 2 Difference: METALLIC_ROUGHNESS = 2 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export enum CullMode Difference: export enum CullMode | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: CullMode; API declaration: NONE = 0 Difference: NONE = 0 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: CullMode; API declaration: FRONT = 1 Difference: FRONT = 1 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: CullMode; API declaration: BACK = 2 Difference: BACK = 2 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface Blend Difference: export interface Blend | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Blend; API declaration: enabled: boolean; Difference: enabled: boolean; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface RenderSort Difference: export interface RenderSort | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: RenderSort; API declaration: renderSortLayer?: number; Difference: renderSortLayer?: number; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: RenderSort; API declaration: renderSortLayerOrder?: number; Difference: renderSortLayerOrder?: number; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface MaterialProperty Difference: export interface MaterialProperty | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MaterialProperty; API declaration: image: Image \| null; Difference: image: Image \| null; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MaterialProperty; API declaration: factor: Vec4; Difference: factor: Vec4; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MaterialProperty; API declaration: sampler?: Sampler; Difference: sampler?: Sampler; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface MetallicRoughnessMaterial Difference: export interface MetallicRoughnessMaterial | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: baseColor: MaterialProperty; Difference: baseColor: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: normal: MaterialProperty; Difference: normal: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: material: MaterialProperty; Difference: material: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: ambientOcclusion: MaterialProperty; Difference: ambientOcclusion: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: emissive: MaterialProperty; Difference: emissive: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: clearCoat: MaterialProperty; Difference: clearCoat: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: clearCoatRoughness: MaterialProperty; Difference: clearCoatRoughness: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: clearCoatNormal: MaterialProperty; Difference: clearCoatNormal: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: sheen: MaterialProperty; Difference: sheen: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MetallicRoughnessMaterial; API declaration: specular: MaterialProperty; Difference: specular: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export enum SamplerFilter Difference: export enum SamplerFilter | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: SamplerFilter; API declaration: NEAREST = 0 Difference: NEAREST = 0 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: SamplerFilter; API declaration: LINEAR = 1 Difference: LINEAR = 1 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export enum SamplerAddressMode Difference: export enum SamplerAddressMode | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: SamplerAddressMode; API declaration: REPEAT = 0 Difference: REPEAT = 0 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: SamplerAddressMode; API declaration: MIRRORED_REPEAT = 1 Difference: MIRRORED_REPEAT = 1 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: SamplerAddressMode; API declaration: CLAMP_TO_EDGE = 2 Difference: CLAMP_TO_EDGE = 2 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface Sampler Difference: export interface Sampler | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Sampler; API declaration: magFilter?: SamplerFilter; Difference: magFilter?: SamplerFilter; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Sampler; API declaration: minFilter?: SamplerFilter; Difference: minFilter?: SamplerFilter; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Sampler; API declaration: mipMapMode?: SamplerFilter; Difference: mipMapMode?: SamplerFilter; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Sampler; API declaration: addressModeU?: SamplerAddressMode; Difference: addressModeU?: SamplerAddressMode; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Sampler; API declaration: addressModeV?: SamplerAddressMode; Difference: addressModeV?: SamplerAddressMode; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface Morpher Difference: export interface Morpher | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Morpher; API declaration: readonly targets: Record<string, number>; Difference: readonly targets: Record<string, number>; | api/graphics3d/SceneResources.d.ts |
| Member migrated from a subclass to its parent class | Class Name: SceneResourceFactory; API declaration: createShader(params: SceneResourceParameters): Promise<Shader>; Difference: createShader(params: SceneResourceParameters): Promise<Shader>; | Class Name: RenderResourceFactory; API declaration: createShader(params: SceneResourceParameters): Promise<Shader>; Difference: createShader(params: SceneResourceParameters): Promise<Shader>; | api/graphics3d/Scene.d.ts |
| Member migrated from a subclass to its parent class | Class Name: SceneResourceFactory; API declaration: createImage(params: SceneResourceParameters): Promise<Image>; Difference: createImage(params: SceneResourceParameters): Promise<Image>; | Class Name: RenderResourceFactory; API declaration: createImage(params: SceneResourceParameters): Promise<Image>; Difference: createImage(params: SceneResourceParameters): Promise<Image>; | api/graphics3d/Scene.d.ts |
| Member migrated from a subclass to its parent class | Class Name: SceneResourceFactory; API declaration: createMesh(params: SceneResourceParameters, geometry: GeometryDefinition): Promise<MeshResource>; Difference: createMesh(params: SceneResourceParameters, geometry: GeometryDefinition): Promise<MeshResource>; | Class Name: RenderResourceFactory; API declaration: createMesh(params: SceneResourceParameters, geometry: GeometryDefinition): Promise<MeshResource>; Difference: createMesh(params: SceneResourceParameters, geometry: GeometryDefinition): Promise<MeshResource>; | api/graphics3d/Scene.d.ts |
| Member migrated from a subclass to its parent class | Class Name: SceneResourceFactory; API declaration: createScene(uri?: ResourceStr): Promise<Scene>; Difference: createScene(uri?: ResourceStr): Promise<Scene>; | Class Name: RenderResourceFactory; API declaration: createScene(uri?: ResourceStr): Promise<Scene>; Difference: createScene(uri?: ResourceStr): Promise<Scene>; | api/graphics3d/Scene.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Scene; API declaration: static getDefaultRenderContext(): RenderContext \| null; Difference: static getDefaultRenderContext(): RenderContext \| null; | api/graphics3d/Scene.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Scene; API declaration: createComponent(node: Node, name: string): Promise<SceneComponent>; Difference: createComponent(node: Node, name: string): Promise<SceneComponent>; | api/graphics3d/Scene.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Scene; API declaration: getComponent(node: Node, name: string): SceneComponent \| null; Difference: getComponent(node: Node, name: string): SceneComponent \| null; | api/graphics3d/Scene.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Camera; API declaration: raycast(viewPosition: Vec2, params: RaycastParameters): Promise<RaycastResult[]>; Difference: raycast(viewPosition: Vec2, params: RaycastParameters): Promise<RaycastResult[]>; | api/graphics3d/SceneNodes.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Geometry; API declaration: readonly morpher?: Morpher; Difference: readonly morpher?: Morpher; | api/graphics3d/SceneNodes.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Material; API declaration: shadowReceiver?: boolean; Difference: shadowReceiver?: boolean; | api/graphics3d/SceneResources.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Material; API declaration: cullMode?: CullMode; Difference: cullMode?: CullMode; | api/graphics3d/SceneResources.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Material; API declaration: blend?: Blend; Difference: blend?: Blend; | api/graphics3d/SceneResources.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Material; API declaration: alphaCutoff?: number; Difference: alphaCutoff?: number; | api/graphics3d/SceneResources.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Material; API declaration: renderSort?: RenderSort; Difference: renderSort?: RenderSort; | api/graphics3d/SceneResources.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Animation; API declaration: speed?: number; Difference: speed?: number; | api/graphics3d/SceneResources.d.ts |
