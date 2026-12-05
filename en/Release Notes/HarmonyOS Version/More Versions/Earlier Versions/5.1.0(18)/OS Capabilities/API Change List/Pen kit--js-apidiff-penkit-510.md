---
title: "Pen kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-penkit-510
fileName: js-apidiff-penkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Pen kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare type InitCallback = () => void; Difference: declare type InitCallback = () => void; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: global; API declaration: declare type ScaleCallback = (scale: number) => void; Difference: declare type ScaleCallback = (scale: number) => void; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: HandwriteComponent; API declaration: defaultPenType?: PenType; Difference: defaultPenType?: PenType; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: HandwriteComponent; API declaration: defaultPenInfo?: PenHspInfo[]; Difference: defaultPenInfo?: PenHspInfo[]; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export interface PenHspInfo Difference: export interface PenHspInfo | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenHspInfo; API declaration: penType: PenType; Difference: penType: PenType; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenHspInfo; API declaration: penWidth: number; Difference: penWidth: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export enum PenType Difference: export enum PenType | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: PEN = 1 Difference: PEN = 1 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: BALLPOINT_PEN = 2 Difference: BALLPOINT_PEN = 2 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: PENCIL = 3 Difference: PENCIL = 3 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: MARKER = 4 Difference: MARKER = 4 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: HIGHLIGHTER_BRUSH = 5 Difference: HIGHLIGHTER_BRUSH = 5 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: MOSAIC = 7 Difference: MOSAIC = 7 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: RUBBER = 8 Difference: RUBBER = 8 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: LASSO = 9 Difference: LASSO = 9 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: PenType; API declaration: LASER = 10 Difference: LASER = 10 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: imageFeaturePicker; API declaration: function pickForResult(x?: number, y?: number, showValue?: boolean): Promise<PickedColorInfo>; Difference: function pickForResult(x?: number, y?: number, showValue?: boolean): Promise<PickedColorInfo>; | api/@hms.officeservice.imageFeaturePicker.d.ts |
| Function changed | Class Name: HandwriteComponent; API declaration: onInit?: () => void; Difference: () => void | Class Name: HandwriteComponent; API declaration: onInit?: InitCallback; Difference: InitCallback | api/@hms.stylus.HandwriteComponent.d.ets |
| Function changed | Class Name: HandwriteComponent; API declaration: onScale?: (scale: number) => void; Difference: (scale: number) => void | Class Name: HandwriteComponent; API declaration: onScale?: ScaleCallback; Difference: ScaleCallback | api/@hms.stylus.HandwriteComponent.d.ets |
| Export symbol added | Class Name: global; API declaration: export interface PenHspInfo Difference: NA | Class Name: global; API declaration: Difference: export interface PenHspInfo | api/@hms.stylus.HandwriteComponent.d.ets |
| Export symbol added | Class Name: global; API declaration: export enum PenType Difference: NA | Class Name: global; API declaration: Difference: export enum PenType | api/@hms.stylus.HandwriteComponent.d.ets |
