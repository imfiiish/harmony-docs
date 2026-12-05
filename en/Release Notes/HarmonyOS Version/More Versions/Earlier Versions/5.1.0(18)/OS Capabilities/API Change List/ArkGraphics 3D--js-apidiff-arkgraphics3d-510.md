---
title: "ArkGraphics 3D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics3d-510
fileName: js-apidiff-arkgraphics3d-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:10"
---
# ArkGraphics 3D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export interface BloomSettings Difference: export interface BloomSettings | api/graphics3d/ScenePostProcessSettings.d.ts |
| API added | NA | Class Name: BloomSettings; API declaration: thresholdHard?: number; Difference: thresholdHard?: number; | api/graphics3d/ScenePostProcessSettings.d.ts |
| API added | NA | Class Name: BloomSettings; API declaration: thresholdSoft?: number; Difference: thresholdSoft?: number; | api/graphics3d/ScenePostProcessSettings.d.ts |
| API added | NA | Class Name: BloomSettings; API declaration: scaleFactor?: number; Difference: scaleFactor?: number; | api/graphics3d/ScenePostProcessSettings.d.ts |
| API added | NA | Class Name: BloomSettings; API declaration: scatter?: number; Difference: scatter?: number; | api/graphics3d/ScenePostProcessSettings.d.ts |
| API added | NA | Class Name: SceneResourceType; API declaration: MESH_RESOURCE = 8 Difference: MESH_RESOURCE = 8 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface MeshResource Difference: export interface MeshResource | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export enum GeometryType Difference: export enum GeometryType | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: GeometryType; API declaration: CUSTOM = 0 Difference: CUSTOM = 0 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: GeometryType; API declaration: CUBE = 1 Difference: CUBE = 1 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: GeometryType; API declaration: PLANE = 2 Difference: PLANE = 2 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: GeometryType; API declaration: SPHERE = 3 Difference: SPHERE = 3 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export abstract class GeometryDefinition Difference: export abstract class GeometryDefinition | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: GeometryDefinition; API declaration: readonly geometryType: GeometryType; Difference: readonly geometryType: GeometryType; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export enum PrimitiveTopology Difference: export enum PrimitiveTopology | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: PrimitiveTopology; API declaration: TRIANGLE_LIST = 0 Difference: TRIANGLE_LIST = 0 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: PrimitiveTopology; API declaration: TRIANGLE_STRIP = 1 Difference: TRIANGLE_STRIP = 1 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export class CustomGeometry Difference: export class CustomGeometry | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CustomGeometry; API declaration: topology?: PrimitiveTopology; Difference: topology?: PrimitiveTopology; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CustomGeometry; API declaration: vertices: Vec3[]; Difference: vertices: Vec3[]; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CustomGeometry; API declaration: indices?: number[]; Difference: indices?: number[]; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CustomGeometry; API declaration: normals?: Vec3[]; Difference: normals?: Vec3[]; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CustomGeometry; API declaration: uvs?: Vec2[]; Difference: uvs?: Vec2[]; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CustomGeometry; API declaration: colors?: Color[]; Difference: colors?: Color[]; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export class CubeGeometry Difference: export class CubeGeometry | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CubeGeometry; API declaration: size: Vec3; Difference: size: Vec3; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export class PlaneGeometry Difference: export class PlaneGeometry | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: PlaneGeometry; API declaration: size: Vec2; Difference: size: Vec2; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export class SphereGeometry Difference: export class SphereGeometry | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: SphereGeometry; API declaration: radius: number; Difference: radius: number; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: SphereGeometry; API declaration: segmentCount: number; Difference: segmentCount: number; | api/graphics3d/SceneTypes.d.ts |
| Initial version changed | Class Name: global; API declaration: export interface RenderParameters Difference: 15 | Class Name: global; API declaration: export interface RenderParameters Difference: 18 | api/graphics3d/Scene.d.ts |
| Initial version changed | Class Name: RenderParameters; API declaration: alwaysRender?: boolean; Difference: 15 | Class Name: RenderParameters; API declaration: alwaysRender?: boolean; Difference: 18 | api/graphics3d/Scene.d.ts |
| Initial version changed | Class Name: Scene; API declaration: renderFrame(params?: RenderParameters): boolean; Difference: 15 | Class Name: Scene; API declaration: renderFrame(params?: RenderParameters): boolean; Difference: 18 | api/graphics3d/Scene.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Scene; API declaration: importNode(name: string, node: Node, parent: Node \| null): Node; Difference: importNode(name: string, node: Node, parent: Node \| null): Node; | api/graphics3d/Scene.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Scene; API declaration: importScene(name: string, scene: Scene, parent: Node \| null): Node; Difference: importScene(name: string, scene: Scene, parent: Node \| null): Node; | api/graphics3d/Scene.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SceneResourceFactory; API declaration: createGeometry(params: SceneNodeParameters, mesh: MeshResource): Promise<Geometry>; Difference: createGeometry(params: SceneNodeParameters, mesh: MeshResource): Promise<Geometry>; | api/graphics3d/Scene.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SceneResourceFactory; API declaration: createMesh(params: SceneResourceParameters, geometry: GeometryDefinition): Promise<MeshResource>; Difference: createMesh(params: SceneResourceParameters, geometry: GeometryDefinition): Promise<MeshResource>; | api/graphics3d/Scene.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SceneResourceFactory; API declaration: createScene(uri?: ResourceStr): Promise<Scene>; Difference: createScene(uri?: ResourceStr): Promise<Scene>; | api/graphics3d/Scene.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PostProcessSettings; API declaration: bloom?: BloomSettings; Difference: bloom?: BloomSettings; | api/graphics3d/ScenePostProcessSettings.d.ts |
