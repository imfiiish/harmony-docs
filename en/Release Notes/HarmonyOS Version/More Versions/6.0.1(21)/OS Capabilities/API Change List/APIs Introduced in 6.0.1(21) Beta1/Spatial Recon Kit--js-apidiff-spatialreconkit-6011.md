---
title: "Spatial Recon Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-spatialreconkit-6011
fileName: js-apidiff-spatialreconkit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# Spatial Recon Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace spatialRender Difference: declare namespace spatialRender | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export interface GSImportSettings Difference: export interface GSImportSettings | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSImportSettings; API declaration: uri: string; Difference: uri: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSImportSettings; API declaration: offset?: number; Difference: offset?: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export interface GSNode Difference: export interface GSNode | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export class GSPlugin Difference: export class GSPlugin | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static readonly PLUGIN_ID: string; Difference: static readonly PLUGIN_ID: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static readonly RETRO_EFFECT_ID: string; Difference: static readonly RETRO_EFFECT_ID: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static readonly COMIC_EFFECT_ID: string; Difference: static readonly COMIC_EFFECT_ID: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static readonly OBRA_DINN_EFFECT_ID: string; Difference: static readonly OBRA_DINN_EFFECT_ID: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static readonly COLOR_EDITING_EFFECT_ID: string; Difference: static readonly COLOR_EDITING_EFFECT_ID: string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static loadGSNode(scene: Scene, params: GSImportSettings, parent?: Node): Promise<GSNode>; Difference: static loadGSNode(scene: Scene, params: GSImportSettings, parent?: Node): Promise<GSNode>; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export interface RetroEffect Difference: export interface RetroEffect | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffect; API declaration: colorNum: number; Difference: colorNum: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffect; API declaration: pixelSize: number; Difference: pixelSize: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffect; API declaration: blendEnabled: boolean; Difference: blendEnabled: boolean; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffect; API declaration: curve: number; Difference: curve: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export interface ComicEffect Difference: export interface ComicEffect | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ComicEffect; API declaration: lineThreshold: number; Difference: lineThreshold: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ComicEffect; API declaration: lineColor: Color; Difference: lineColor: Color; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export interface ObraDinnEffect Difference: export interface ObraDinnEffect | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffect; API declaration: noiseStrength: number; Difference: noiseStrength: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffect; API declaration: threshold: number; Difference: threshold: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffect; API declaration: foregroundColor: Color; Difference: foregroundColor: Color; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffect; API declaration: backgroundColor: Color; Difference: backgroundColor: Color; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export interface ColorEditingEffect Difference: export interface ColorEditingEffect | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffect; API declaration: exposure: number; Difference: exposure: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffect; API declaration: contrast: number; Difference: contrast: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffect; API declaration: temperature: number; Difference: temperature: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffect; API declaration: tint: number; Difference: tint: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffect; API declaration: saturation: number; Difference: saturation: number; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffect; API declaration: vibrance: number; Difference: vibrance: number; | api/@hms.graphics.spatialRender.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.graphics.spatialRender.d.ts Difference: SpatialReconKit | api/@hms.graphics.spatialRender.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: kits@kit.SpatialReconKit.d.ts Difference: SpatialReconKit | kits/@kit.SpatialReconKit.d.ts |
