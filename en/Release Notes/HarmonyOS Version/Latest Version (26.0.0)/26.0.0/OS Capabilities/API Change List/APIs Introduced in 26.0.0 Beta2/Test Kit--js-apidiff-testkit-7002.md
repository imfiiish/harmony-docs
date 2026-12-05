---
title: "Test Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-testkit-7002
fileName: js-apidiff-testkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Test Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：Driver； API declaration：drag(startx: number, starty: number, endx: number, endy: number, speed?: number): Promise<void>; Difference：NA | Class Name：Driver； API declaration：drag(startx: number, starty: number, endx: number, endy: number, speed?: number): Promise<void>; Difference：401 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：On； API declaration：beforeComponent(com: Component): On; Difference：beforeComponent(com: Component): On; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：On； API declaration：afterComponent(com: Component): On; Difference：afterComponent(com: Component): On; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：On； API declaration：withinComponent(com: Component): On; Difference：withinComponent(com: Component): On; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：Driver； API declaration：clickAtWithOptions(point: Point, options?: TouchOptions): Promise<void>; Difference：clickAtWithOptions(point: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：Driver； API declaration：longClickAtWithOptions(point: Point, options?: TouchOptions): Promise<void>; Difference：longClickAtWithOptions(point: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：Driver； API declaration：swipeBetweenWithOptions(from: Point, to: Point, options?: TouchOptions): Promise<void>; Difference：swipeBetweenWithOptions(from: Point, to: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：Driver； API declaration：dragBetweenWithOptions(from: Point, to: Point, options?: TouchOptions): Promise<void>; Difference：dragBetweenWithOptions(from: Point, to: Point, options?: TouchOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name：Driver； API declaration：mouseDragWithOptions(from: Point, to: Point, touchOptions?: TouchOptions, keyOptions?: KeyOptions): Promise<void>; Difference：mouseDragWithOptions(from: Point, to: Point, touchOptions?: TouchOptions, keyOptions?: KeyOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：On； API declaration：isBefore(com: Component): On; Difference：isBefore(com: Component): On; | NA | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：On； API declaration：isAfter(com: Component): On; Difference：isAfter(com: Component): On; | NA | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：On； API declaration：within(com: Component): On; Difference：within(com: Component): On; | NA | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：Driver； API declaration：clickAt(point: Point, options?: TouchOptions): Promise<void>; Difference：clickAt(point: Point, options?: TouchOptions): Promise<void>; | NA | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：Driver； API declaration：longClickAt(point: Point, options?: TouchOptions): Promise<void>; Difference：longClickAt(point: Point, options?: TouchOptions): Promise<void>; | NA | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：Driver； API declaration：swipeBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; Difference：swipeBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; | NA | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：Driver； API declaration：dragBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; Difference：dragBetween(from: Point, to: Point, options?: TouchOptions): Promise<void>; | NA | api/@ohos.UiTest.d.ts |
| API deleted | Class Name：Driver； API declaration：mouseDrag(from: Point, to: Point, touchOptions?: TouchOptions, keyOptions?: KeyOptions): Promise<void>; Difference：mouseDrag(from: Point, to: Point, touchOptions?: TouchOptions, keyOptions?: KeyOptions): Promise<void>; | NA | api/@ohos.UiTest.d.ts |
