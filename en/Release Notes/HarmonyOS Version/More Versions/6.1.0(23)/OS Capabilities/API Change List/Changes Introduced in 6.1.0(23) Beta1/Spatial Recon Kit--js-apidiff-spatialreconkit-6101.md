---
title: "Spatial Recon Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-spatialreconkit-6101
fileName: js-apidiff-spatialreconkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Spatial Recon Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API model switched | Class Name: global; API declaration: declare namespace spatialRender Difference: NA | Class Name: global; API declaration: declare namespace spatialRender Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: spatialRender; API declaration: export interface GSImportSettings Difference: NA | Class Name: spatialRender; API declaration: export interface GSImportSettings Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: GSImportSettings; API declaration: uri: string; Difference: NA | Class Name: GSImportSettings; API declaration: uri: string; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: GSImportSettings; API declaration: offset?: number; Difference: NA | Class Name: GSImportSettings; API declaration: offset?: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: spatialRender; API declaration: export interface GSNode Difference: NA | Class Name: spatialRender; API declaration: export interface GSNode Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: spatialRender; API declaration: export class GSPlugin Difference: NA | Class Name: spatialRender; API declaration: export class GSPlugin Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: GSPlugin; API declaration: static loadGSNode(scene: Scene, params: GSImportSettings, parent?: Node): Promise<GSNode>; Difference: NA | Class Name: GSPlugin; API declaration: static loadGSNode(scene: Scene, params: GSImportSettings, parent?: Node): Promise<GSNode>; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: spatialRender; API declaration: export interface RetroEffect Difference: NA | Class Name: spatialRender; API declaration: export interface RetroEffect Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: RetroEffect; API declaration: colorNum: number; Difference: NA | Class Name: RetroEffect; API declaration: colorNum: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: RetroEffect; API declaration: pixelSize: number; Difference: NA | Class Name: RetroEffect; API declaration: pixelSize: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: RetroEffect; API declaration: blendEnabled: boolean; Difference: NA | Class Name: RetroEffect; API declaration: blendEnabled: boolean; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: RetroEffect; API declaration: curve: number; Difference: NA | Class Name: RetroEffect; API declaration: curve: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: spatialRender; API declaration: export interface ComicEffect Difference: NA | Class Name: spatialRender; API declaration: export interface ComicEffect Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ComicEffect; API declaration: lineThreshold: number; Difference: NA | Class Name: ComicEffect; API declaration: lineThreshold: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ComicEffect; API declaration: lineColor: Color; Difference: NA | Class Name: ComicEffect; API declaration: lineColor: Color; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: spatialRender; API declaration: export interface ObraDinnEffect Difference: NA | Class Name: spatialRender; API declaration: export interface ObraDinnEffect Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ObraDinnEffect; API declaration: noiseStrength: number; Difference: NA | Class Name: ObraDinnEffect; API declaration: noiseStrength: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ObraDinnEffect; API declaration: threshold: number; Difference: NA | Class Name: ObraDinnEffect; API declaration: threshold: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ObraDinnEffect; API declaration: foregroundColor: Color; Difference: NA | Class Name: ObraDinnEffect; API declaration: foregroundColor: Color; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ObraDinnEffect; API declaration: backgroundColor: Color; Difference: NA | Class Name: ObraDinnEffect; API declaration: backgroundColor: Color; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: spatialRender; API declaration: export interface ColorEditingEffect Difference: NA | Class Name: spatialRender; API declaration: export interface ColorEditingEffect Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ColorEditingEffect; API declaration: exposure: number; Difference: NA | Class Name: ColorEditingEffect; API declaration: exposure: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ColorEditingEffect; API declaration: contrast: number; Difference: NA | Class Name: ColorEditingEffect; API declaration: contrast: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ColorEditingEffect; API declaration: temperature: number; Difference: NA | Class Name: ColorEditingEffect; API declaration: temperature: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ColorEditingEffect; API declaration: tint: number; Difference: NA | Class Name: ColorEditingEffect; API declaration: tint: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ColorEditingEffect; API declaration: saturation: number; Difference: NA | Class Name: ColorEditingEffect; API declaration: saturation: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API model switched | Class Name: ColorEditingEffect; API declaration: vibrance: number; Difference: NA | Class Name: ColorEditingEffect; API declaration: vibrance: number; Difference: stagemodelonly | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static get PLUGIN_ID(): string; Difference: static get PLUGIN_ID(): string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static get RETRO_EFFECT_ID(): string; Difference: static get RETRO_EFFECT_ID(): string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static get COMIC_EFFECT_ID(): string; Difference: static get COMIC_EFFECT_ID(): string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static get OBRA_DINN_EFFECT_ID(): string; Difference: static get OBRA_DINN_EFFECT_ID(): string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: GSPlugin; API declaration: static get COLOR_EDITING_EFFECT_ID(): string; Difference: static get COLOR_EDITING_EFFECT_ID(): string; | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export enum RetroEffectParams Difference: export enum RetroEffectParams | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffectParams; API declaration: COLOR_NUM = 'colorNum' Difference: COLOR_NUM = 'colorNum' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffectParams; API declaration: PIXEL_SIZE = 'pixelSize' Difference: PIXEL_SIZE = 'pixelSize' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffectParams; API declaration: BLEND_ENABLED = 'blendEnabled' Difference: BLEND_ENABLED = 'blendEnabled' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: RetroEffectParams; API declaration: CURVE = 'curve' Difference: CURVE = 'curve' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export enum ComicEffectParams Difference: export enum ComicEffectParams | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ComicEffectParams; API declaration: LINE_THRESHOLD = 'lineThreshold' Difference: LINE_THRESHOLD = 'lineThreshold' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ComicEffectParams; API declaration: LINE_COLOR = 'lineColor' Difference: LINE_COLOR = 'lineColor' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export enum ObraDinnEffectParams Difference: export enum ObraDinnEffectParams | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffectParams; API declaration: NOISE_STRENGTH = 'noiseStrength' Difference: NOISE_STRENGTH = 'noiseStrength' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffectParams; API declaration: THRESHOLD = 'threshold' Difference: THRESHOLD = 'threshold' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffectParams; API declaration: FOREGROUND_COLOR = 'foregroundColor' Difference: FOREGROUND_COLOR = 'foregroundColor' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ObraDinnEffectParams; API declaration: BACKGROUND_COLOR = 'backgroundColor' Difference: BACKGROUND_COLOR = 'backgroundColor' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: spatialRender; API declaration: export enum ColorEditingEffectParams Difference: export enum ColorEditingEffectParams | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffectParams; API declaration: EXPOSURE = 'exposure' Difference: EXPOSURE = 'exposure' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffectParams; API declaration: CONTRAST = 'contrast' Difference: CONTRAST = 'contrast' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffectParams; API declaration: TEMPERATURE = 'temperature' Difference: TEMPERATURE = 'temperature' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffectParams; API declaration: TINT = 'tint' Difference: TINT = 'tint' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffectParams; API declaration: SATURATION = 'saturation' Difference: SATURATION = 'saturation' | api/@hms.graphics.spatialRender.d.ts |
| API added | NA | Class Name: ColorEditingEffectParams; API declaration: VIBRANCE = 'vibrance' Difference: VIBRANCE = 'vibrance' | api/@hms.graphics.spatialRender.d.ts |
| API deleted | Class Name: GSPlugin; API declaration: static readonly PLUGIN_ID: string; Difference: static readonly PLUGIN_ID: string; | NA | api/@hms.graphics.spatialRender.d.ts |
| API deleted | Class Name: GSPlugin; API declaration: static readonly RETRO_EFFECT_ID: string; Difference: static readonly RETRO_EFFECT_ID: string; | NA | api/@hms.graphics.spatialRender.d.ts |
| API deleted | Class Name: GSPlugin; API declaration: static readonly COMIC_EFFECT_ID: string; Difference: static readonly COMIC_EFFECT_ID: string; | NA | api/@hms.graphics.spatialRender.d.ts |
| API deleted | Class Name: GSPlugin; API declaration: static readonly OBRA_DINN_EFFECT_ID: string; Difference: static readonly OBRA_DINN_EFFECT_ID: string; | NA | api/@hms.graphics.spatialRender.d.ts |
| API deleted | Class Name: GSPlugin; API declaration: static readonly COLOR_EDITING_EFFECT_ID: string; Difference: static readonly COLOR_EDITING_EFFECT_ID: string; | NA | api/@hms.graphics.spatialRender.d.ts |
