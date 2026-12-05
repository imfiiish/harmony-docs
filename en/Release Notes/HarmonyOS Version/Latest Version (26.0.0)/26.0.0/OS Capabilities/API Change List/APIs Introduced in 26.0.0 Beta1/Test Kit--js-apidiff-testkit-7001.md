---
title: "Test Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-testkit-7001
fileName: js-apidiff-testkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Test Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name：Driver； API declaration：drag(startx: number, starty: number, endx: number, endy: number, speed?: number): Promise<void>; Difference：401 | Class Name：Driver； API declaration：drag(startx: number, starty: number, endx: number, endy: number, speed?: number): Promise<void>; Difference：NA | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：global； API declaration：declare interface KeyOptions Difference：declare interface KeyOptions | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：KeyOptions； API declaration：key1?: number; Difference：key1?: number; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：KeyOptions； API declaration：key2?: number; Difference：key2?: number; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：global； API declaration：declare interface TouchOptions Difference：declare interface TouchOptions | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：TouchOptions； API declaration：speed?: number; Difference：speed?: number; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：TouchOptions； API declaration：duration?: number; Difference：duration?: number; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：TouchOptions； API declaration：pressure?: number; Difference：pressure?: number; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum PenKey Difference：declare enum PenKey | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenKey； API declaration：HANDWRITING = 0 Difference：HANDWRITING = 0 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenKey； API declaration：SMART = 1 Difference：SMART = 1 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenKey； API declaration：AIR_MOUSE = 2 Difference：AIR_MOUSE = 2 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum PenMode Difference：declare enum PenMode | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenMode； API declaration：HANDWRITING = 0 Difference：HANDWRITING = 0 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenMode； API declaration：AIR_MOUSE = 1 Difference：AIR_MOUSE = 1 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum PenKeyOperation Difference：declare enum PenKeyOperation | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenKeyOperation； API declaration：CLICK = 0 Difference：CLICK = 0 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenKeyOperation； API declaration：DOUBLE_CLICK = 1 Difference：DOUBLE_CLICK = 1 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：global； API declaration：declare interface PenKeyOperationOptions Difference：declare interface PenKeyOperationOptions | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：PenKeyOperationOptions； API declaration：point?: Point; Difference：point?: Point; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：Driver； API declaration：dumpLayout(savePath: string, displayId?: number): Promise<boolean>; Difference：dumpLayout(savePath: string, displayId?: number): Promise<boolean>; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：Driver； API declaration：triggerPenKey(key: PenKey, mode: PenMode, operation: PenKeyOperation, options?: PenKeyOperationOptions): Promise<void>; Difference：triggerPenKey(key: PenKey, mode: PenMode, operation: PenKeyOperation, options?: PenKeyOperationOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：global； API declaration：type OnStopFn = () => void; Difference：type OnStopFn = () => void; | api/@ohos.application.testRunner.d.ts |
| API added | NA | Class Name：TestRunner； API declaration：onStop?: OnStopFn; Difference：onStop?: OnStopFn; | api/@ohos.application.testRunner.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name：Driver； API declaration：clickAt(point: Point): Promise<void>; Difference：clickAt(point: Point): Promise<void>; | Class Name：Driver； API declaration：clickAt(point: Point, options?: TouchOptions): Promise<void>; Difference：clickAt(point: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：On； API declaration：isBefore(on: On): On; Difference：isBefore(on: On): On; | Class Name：On； API declaration：isBefore(com: Component): On; Difference：isBefore(com: Component): On; | api/@ohos.UiTest.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：On； API declaration：isAfter(on: On): On; Difference：isAfter(on: On): On; | Class Name：On； API declaration：isAfter(com: Component): On; Difference：isAfter(com: Component): On; | api/@ohos.UiTest.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：On； API declaration：within(on: On): On; Difference：within(on: On): On; | Class Name：On； API declaration：within(com: Component): On; Difference：within(com: Component): On; | api/@ohos.UiTest.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：Driver； API declaration：longClickAt(point: Point, duration?: number): Promise<void>; Difference：longClickAt(point: Point, duration?: number): Promise<void>; | Class Name：Driver； API declaration：longClickAt(point: Point, options?: TouchOptions): Promise<void>; Difference：longClickAt(point: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：Driver； API declaration：swipeBetween(from: Point, to: Point, speed?: number): Promise<void>; Difference：swipeBetween(from: Point, to: Point, speed?: number): Promise<void>; | Class Name：Driver； API declaration：swipeBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; Difference：swipeBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：Driver； API declaration：dragBetween(from: Point, to: Point, speed?: number, duration?: number): Promise<void>; Difference：dragBetween(from: Point, to: Point, speed?: number, duration?: number): Promise<void>; | Class Name：Driver； API declaration：dragBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; Difference：dragBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name：Driver； API declaration：mouseDrag(from: Point, to: Point, speed?: number, duration?: number): Promise<void>; Difference：mouseDrag(from: Point, to: Point, speed?: number, duration?: number): Promise<void>; | Class Name：Driver； API declaration：mouseDrag(from: Point, to: Point, touchOptions?: TouchOptions, keyOptions?: KeyOptions): Promise<void>; Difference：mouseDrag(from: Point, to: Point, touchOptions?: TouchOptions, keyOptions?: KeyOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
