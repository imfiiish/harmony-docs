---
title: "ArkGraphics 3D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics3d-6101
fileName: js-apidiff-arkgraphics3d-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkGraphics 3D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export interface RenderConfiguration Difference: export interface RenderConfiguration | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: RenderConfiguration; API declaration: shadowResolution?: Vec2; Difference: shadowResolution?: Vec2; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: Scene; API declaration: get environment(): Environment; Difference: get environment(): Environment; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: Scene; API declaration: get animations(): Animation[]; Difference: get animations(): Animation[]; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: Scene; API declaration: get root(): Node \| null; Difference: get root(): Node \| null; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: Scene; API declaration: get renderConfiguration(): RenderConfiguration; Difference: get renderConfiguration(): RenderConfiguration; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: Scene; API declaration: cloneNode(node: Node, parent: Node, name: string): Node \| null; Difference: cloneNode(node: Node, parent: Node, name: string): Node \| null; | api/graphics3d/Scene.d.ts |
| API added | NA | Class Name: GeometryType; API declaration: CYLINDER = 4 Difference: CYLINDER = 4 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: GeometryDefinition; API declaration: get geometryType(): GeometryType; Difference: get geometryType(): GeometryType; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export interface Mat4x4 Difference: export interface Mat4x4 | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: Mat4x4; API declaration: x: Vec4; Difference: x: Vec4; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: Mat4x4; API declaration: y: Vec4; Difference: y: Vec4; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: Mat4x4; API declaration: z: Vec4; Difference: z: Vec4; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: Mat4x4; API declaration: w: Vec4; Difference: w: Vec4; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CustomGeometry; API declaration: get vertices(): Vec3[]; Difference: get vertices(): Vec3[]; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CubeGeometry; API declaration: get size(): Vec3; Difference: get size(): Vec3; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: PlaneGeometry; API declaration: get size(): Vec2; Difference: get size(): Vec2; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: SphereGeometry; API declaration: get radius(): number; Difference: get radius(): number; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: SphereGeometry; API declaration: get segmentCount(): number; Difference: get segmentCount(): number; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: global; API declaration: export declare class CylinderGeometry Difference: export declare class CylinderGeometry | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CylinderGeometry; API declaration: get radius(): number; Difference: get radius(): number; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CylinderGeometry; API declaration: get height(): number; Difference: get height(): number; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: CylinderGeometry; API declaration: get segmentCount(): number; Difference: get segmentCount(): number; | api/graphics3d/SceneTypes.d.ts |
| API added | NA | Class Name: SpotLight; API declaration: innerAngle?: number; Difference: innerAngle?: number; | api/graphics3d/SceneNodes.d.ts |
| API added | NA | Class Name: SpotLight; API declaration: outerAngle?: number; Difference: outerAngle?: number; | api/graphics3d/SceneNodes.d.ts |
| API added | NA | Class Name: Camera; API declaration: getViewMatrix(): Mat4x4; Difference: getViewMatrix(): Mat4x4; | api/graphics3d/SceneNodes.d.ts |
| API added | NA | Class Name: Camera; API declaration: getProjectionMatrix(): Mat4x4; Difference: getProjectionMatrix(): Mat4x4; | api/graphics3d/SceneNodes.d.ts |
| API added | NA | Class Name: Shader; API declaration: setShaderInputs(inputs: Record<string, number \| Vec2 \| Vec3 \| Vec4 \| Image>): void; Difference: setShaderInputs(inputs: Record<string, number \| Vec2 \| Vec3 \| Vec4 \| Image>): void; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MaterialType; API declaration: UNLIT = 3 Difference: UNLIT = 3 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: MaterialType; API declaration: OCCLUSION = 4 Difference: OCCLUSION = 4 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export enum PolygonMode Difference: export enum PolygonMode | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: PolygonMode; API declaration: FILL = 0 Difference: FILL = 0 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: PolygonMode; API declaration: LINE = 1 Difference: LINE = 1 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: PolygonMode; API declaration: POINT = 2 Difference: POINT = 2 | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Material; API declaration: polygonMode?: PolygonMode; Difference: polygonMode?: PolygonMode; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface UnlitMaterial Difference: export interface UnlitMaterial | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: UnlitMaterial; API declaration: baseColor: MaterialProperty; Difference: baseColor: MaterialProperty; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: global; API declaration: export interface OcclusionMaterial Difference: export interface OcclusionMaterial | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Environment; API declaration: environmentRotation?: Quaternion; Difference: environmentRotation?: Quaternion; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Effect; API declaration: getPropertyValue(propertyName: string): Object \| null \| undefined; Difference: getPropertyValue(propertyName: string): Object \| null \| undefined; | api/graphics3d/SceneResources.d.ts |
| API added | NA | Class Name: Effect; API declaration: setPropertyValue(propertyName: string, value: Object \| undefined): boolean; Difference: setPropertyValue(propertyName: string, value: Object \| undefined): boolean; | api/graphics3d/SceneResources.d.ts |
| API deleted | Class Name: Scene; API declaration: environment: Environment; Difference: environment: Environment; | NA | api/graphics3d/Scene.d.ts |
| API deleted | Class Name: Scene; API declaration: readonly animations: Animation[]; Difference: readonly animations: Animation[]; | NA | api/graphics3d/Scene.d.ts |
| API deleted | Class Name: Scene; API declaration: readonly root: Node \| null; Difference: readonly root: Node \| null; | NA | api/graphics3d/Scene.d.ts |
| API deleted | Class Name: GeometryDefinition; API declaration: readonly geometryType: GeometryType; Difference: readonly geometryType: GeometryType; | NA | api/graphics3d/SceneTypes.d.ts |
| API deleted | Class Name: CustomGeometry; API declaration: vertices: Vec3[]; Difference: vertices: Vec3[]; | NA | api/graphics3d/SceneTypes.d.ts |
| API deleted | Class Name: CubeGeometry; API declaration: size: Vec3; Difference: size: Vec3; | NA | api/graphics3d/SceneTypes.d.ts |
| API deleted | Class Name: PlaneGeometry; API declaration: size: Vec2; Difference: size: Vec2; | NA | api/graphics3d/SceneTypes.d.ts |
| API deleted | Class Name: SphereGeometry; API declaration: radius: number; Difference: radius: number; | NA | api/graphics3d/SceneTypes.d.ts |
| API deleted | Class Name: SphereGeometry; API declaration: segmentCount: number; Difference: segmentCount: number; | NA | api/graphics3d/SceneTypes.d.ts |
