---
title: "Penkit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-penkit-7002
fileName: js-apidiff-penkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Penkit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：PickedColorInfo； API declaration：brightness?: number; Difference：brightness?: number; | api/@hms.officeservice.imageFeaturePicker.d.ts |
| API added | NA | Class Name：imageFeaturePicker； API declaration：function pickHdrForResult(x?: number, y?: number): Promise<PickedColorInfo>; Difference：function pickHdrForResult(x?: number, y?: number): Promise<PickedColorInfo>; | api/@hms.officeservice.imageFeaturePicker.d.ts |
| API added | NA | Class Name：imageFeaturePicker； API declaration：function pickHdrForResult(x?: number, y?: number, showValue?: boolean): Promise<PickedColorInfo>; Difference：function pickHdrForResult(x?: number, y?: number, showValue?: boolean): Promise<PickedColorInfo>; | api/@hms.officeservice.imageFeaturePicker.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：function isSensorSupported(): boolean; Difference：function isSensorSupported(): boolean; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：function onAccelerometer(receiver: Callback<AccelerometerEvent>): void; Difference：function onAccelerometer(receiver: Callback<AccelerometerEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：function offAccelerometer(receiver?: Callback<AccelerometerEvent>): void; Difference：function offAccelerometer(receiver?: Callback<AccelerometerEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：interface AccelerometerData Difference：interface AccelerometerData | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：AccelerometerData； API declaration：x: number; Difference：x: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：AccelerometerData； API declaration：y: number; Difference：y: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：AccelerometerData； API declaration：z: number; Difference：z: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：interface AccelerometerEvent Difference：interface AccelerometerEvent | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：AccelerometerEvent； API declaration：accelerometerData: AccelerometerData[]; Difference：accelerometerData: AccelerometerData[]; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：AccelerometerEvent； API declaration：timestamp: number; Difference：timestamp: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：function onGyroscope(receiver: Callback<GyroscopeEvent>): void; Difference：function onGyroscope(receiver: Callback<GyroscopeEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：function offGyroscope(receiver?: Callback<GyroscopeEvent>): void; Difference：function offGyroscope(receiver?: Callback<GyroscopeEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：interface GyroscopeData Difference：interface GyroscopeData | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：GyroscopeData； API declaration：x: number; Difference：x: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：GyroscopeData； API declaration：y: number; Difference：y: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：GyroscopeData； API declaration：z: number; Difference：z: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：interface GyroscopeEvent Difference：interface GyroscopeEvent | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：GyroscopeEvent； API declaration：gyroscopeData: GyroscopeData[]; Difference：gyroscopeData: GyroscopeData[]; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：GyroscopeEvent； API declaration：timestamp: number; Difference：timestamp: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：function onSensor(receiver: Callback<SensorEvent>): void; Difference：function onSensor(receiver: Callback<SensorEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：function offSensor(receiver?: Callback<SensorEvent>): void; Difference：function offSensor(receiver?: Callback<SensorEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：interface SensorData Difference：interface SensorData | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：SensorData； API declaration：accelerometerData: AccelerometerData; Difference：accelerometerData: AccelerometerData; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：SensorData； API declaration：gyroscopeData: GyroscopeData; Difference：gyroscopeData: GyroscopeData; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：stylusInteraction； API declaration：interface SensorEvent Difference：interface SensorEvent | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：SensorEvent； API declaration：sensorData: SensorData[]; Difference：sensorData: SensorData[]; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：SensorEvent； API declaration：timestamp: number; Difference：timestamp: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name：global； API declaration：export class StylusFrameBoost Difference：export class StylusFrameBoost | api/@hms.stylus.handwrite.d.ts |
| API added | NA | Class Name：StylusFrameBoost； API declaration：forceRefreshOneFrame(action: number): number; Difference：forceRefreshOneFrame(action: number): number; | api/@hms.stylus.handwrite.d.ts |
| API added | NA | Class Name：HandwriteComponent； API declaration：hiddenTools?: HiddenConfig; Difference：hiddenTools?: HiddenConfig; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：global； API declaration：export enum HiddenToolType Difference：export enum HiddenToolType | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：PEN = 1 Difference：PEN = 1 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：PENCIL = 3 Difference：PENCIL = 3 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：MARKER = 4 Difference：MARKER = 4 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：HIGHLIGHTER_BRUSH = 5 Difference：HIGHLIGHTER_BRUSH = 5 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：MOSAIC = 7 Difference：MOSAIC = 7 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：LASSO = 1048576 Difference：LASSO = 1048576 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：LASER = 3145728 Difference：LASER = 3145728 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenToolType； API declaration：GRAPHICS_TOOLS = 4194304 Difference：GRAPHICS_TOOLS = 4194304 | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：global； API declaration：export interface HiddenConfig Difference：export interface HiddenConfig | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenConfig； API declaration：hiddenOptionalTools?: HiddenToolType[]; Difference：hiddenOptionalTools?: HiddenToolType[]; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name：HiddenConfig； API declaration：hiddenArcBox?: boolean; Difference：hiddenArcBox?: boolean; | api/@hms.stylus.HandwriteComponent.d.ets |
