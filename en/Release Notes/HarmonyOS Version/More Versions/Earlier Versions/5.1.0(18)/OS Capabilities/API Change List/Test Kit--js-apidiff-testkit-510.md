---
title: "Test Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-testkit-510
fileName: js-apidiff-testkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Test Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: MatchPattern; API declaration: REG_EXP = 4 Difference: REG_EXP = 4 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name: MatchPattern; API declaration: REG_EXP_ICASE = 5 Difference: REG_EXP_ICASE = 5 | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface TouchPadSwipeOptions Difference: declare interface TouchPadSwipeOptions | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name: TouchPadSwipeOptions; API declaration: stay?: boolean; Difference: stay?: boolean; | api/@ohos.UiTest.d.ts |
| API added | NA | Class Name: TouchPadSwipeOptions; API declaration: speed?: number; Difference: speed?: number; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: On; API declaration: hint(val: string, pattern?: MatchPattern): On; Difference: hint(val: string, pattern?: MatchPattern): On; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Component; API declaration: getHint(): Promise<string>; Difference: getHint(): Promise<string>; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Driver; API declaration: touchPadMultiFingerSwipe(fingers: number, direction: UiDirection, options?: TouchPadSwipeOptions): Promise<void>; Difference: touchPadMultiFingerSwipe(fingers: number, direction: UiDirection, options?: TouchPadSwipeOptions): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Driver; API declaration: penClick(point: Point): Promise<void>; Difference: penClick(point: Point): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Driver; API declaration: penLongClick(point: Point, pressure?: number): Promise<void>; Difference: penLongClick(point: Point, pressure?: number): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Driver; API declaration: penDoubleClick(point: Point): Promise<void>; Difference: penDoubleClick(point: Point): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Driver; API declaration: penSwipe(startPoint: Point, endPoint: Point, speed?: number, pressure?: number): Promise<void>; Difference: penSwipe(startPoint: Point, endPoint: Point, speed?: number, pressure?: number): Promise<void>; | api/@ohos.UiTest.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Driver; API declaration: injectPenPointerAction(pointers: PointerMatrix, speed?: number, pressure?: number): Promise<void>; Difference: injectPenPointerAction(pointers: PointerMatrix, speed?: number, pressure?: number): Promise<void>; | api/@ohos.UiTest.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: On; API declaration: id(id: string): On; Difference: id(id: string): On; | Class Name: On; API declaration: id(id: string, pattern: MatchPattern): On; Difference: id(id: string, pattern: MatchPattern): On; | api/@ohos.UiTest.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: On; API declaration: type(tp: string): On; Difference: type(tp: string): On; | Class Name: On; API declaration: type(tp: string, pattern: MatchPattern): On; Difference: type(tp: string, pattern: MatchPattern): On; | api/@ohos.UiTest.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: Component; API declaration: scrollSearch(on: On): Promise<Component>; Difference: scrollSearch(on: On): Promise<Component>; | Class Name: Component; API declaration: scrollSearch(on: On, vertical?: boolean, offset?: number): Promise<Component>; Difference: scrollSearch(on: On, vertical?: boolean, offset?: number): Promise<Component>; | api/@ohos.UiTest.d.ts |
