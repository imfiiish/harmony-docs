---
title: "Spatial Recon Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-spatialreconkit-7002
fileName: js-apidiff-spatialreconkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Spatial Recon Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace spatialEdit Difference：declare namespace spatialEdit | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：spatialEdit； API declaration：export enum PaintMode Difference：export enum PaintMode | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：PaintMode； API declaration：REPLACE = 0 Difference：REPLACE = 0 | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：PaintMode； API declaration：MULTIPLY = 1 Difference：MULTIPLY = 1 | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：PaintMode； API declaration：ADD = 2 Difference：ADD = 2 | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：spatialEdit； API declaration：export class GSEdit Difference：export class GSEdit | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：static editGSNode(node: spatialRender.GSNode): GSEdit \| undefined; Difference：static editGSNode(node: spatialRender.GSNode): GSEdit \| undefined; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：selectBy2DBox(rect: Rect): void; Difference：selectBy2DBox(rect: Rect): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：selectBy3DBox(aabb: Aabb): void; Difference：selectBy3DBox(aabb: Aabb): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：selectByIndex(indices: number[]): void; Difference：selectByIndex(indices: number[]): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：selectBy2DMask(mask: image.PixelMap): void; Difference：selectBy2DMask(mask: image.PixelMap): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：invertSelection(): void; Difference：invertSelection(): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：clearSelection(): void; Difference：clearSelection(): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：transform(matrix: Mat4x4): void; Difference：transform(matrix: Mat4x4): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：paint(color: Color, mode: PaintMode): void; Difference：paint(color: Color, mode: PaintMode): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：remove(): void; Difference：remove(): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：undo(): void; Difference：undo(): void; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：getRecommended3DBox(ori: Vec3, dir: Vec3): Aabb; Difference：getRecommended3DBox(ori: Vec3, dir: Vec3): Aabb; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：saveToPLY(uri: string): Promise<boolean>; Difference：saveToPLY(uri: string): Promise<boolean>; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：GSEdit； API declaration：extract3DMainBody(pressPoint: Vec2): Promise<boolean>; Difference：extract3DMainBody(pressPoint: Vec2): Promise<boolean>; | api/@hms.graphics.spatialEdit.d.ts |
| API added | NA | Class Name：spatialRender； API declaration：export interface TiledGSImportSettings Difference：export interface TiledGSImportSettings | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：TiledGSImportSettings； API declaration：uri: string; Difference：uri: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：spatialRender； API declaration：export interface TiledGSNode Difference：export interface TiledGSNode | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：TiledGSNode； API declaration：setCamera(camera: Camera): void; Difference：setCamera(camera: Camera): void; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：TiledGSNode； API declaration：setTileRequestCallback(callback: GSTileRequestCallback \| null): void; Difference：setTileRequestCallback(callback: GSTileRequestCallback \| null): void; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：TiledGSNode； API declaration：notifyTileReady(tile: GSTile): void; Difference：notifyTileReady(tile: GSTile): void; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：GSPlugin； API declaration：static loadTiledGSNode(scene: Scene, params: TiledGSImportSettings, parent?: Node): Promise<TiledGSNode>; Difference：static loadTiledGSNode(scene: Scene, params: TiledGSImportSettings, parent?: Node): Promise<TiledGSNode>; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：spatialRender； API declaration：export interface GSTile Difference：export interface GSTile | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：GSTile； API declaration：uri: string; Difference：uri: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name：spatialRender； API declaration：export type GSTileRequestCallback = (tiles: GSTile[]) => void; Difference：export type GSTileRequestCallback = (tiles: GSTile[]) => void; | api/@hms.graphics.spatialRender.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.graphics.spatialEdit.d.ts Difference：SpatialReconKit | api/@hms.graphics.spatialEdit.d.ts |
