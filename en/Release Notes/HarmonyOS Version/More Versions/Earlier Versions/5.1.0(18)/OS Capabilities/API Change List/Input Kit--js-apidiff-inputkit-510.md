---
title: "Input Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-inputkit-510
fileName: js-apidiff-inputkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Input Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: pointer; API declaration: function setPointerVisible(visible: boolean, callback: AsyncCallback<void>): void; Difference: NA | Class Name: pointer; API declaration: function setPointerVisible(visible: boolean, callback: AsyncCallback<void>): void; Difference: 801 | api/@ohos.multimodalInput.pointer.d.ts |
| Error code added | Class Name: pointer; API declaration: function setPointerVisible(visible: boolean): Promise<void>; Difference: NA | Class Name: pointer; API declaration: function setPointerVisible(visible: boolean): Promise<void>; Difference: 801 | api/@ohos.multimodalInput.pointer.d.ts |
| API added | NA | Class Name: PointerStyle; API declaration: MIDDLE_BTN_EAST_WEST Difference: MIDDLE_BTN_EAST_WEST | api/@ohos.multimodalInput.pointer.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: KEYCODE_DAGGER_CLICK = 3211 Difference: KEYCODE_DAGGER_CLICK = 3211 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: KEYCODE_DAGGER_DOUBLE_CLICK = 3212 Difference: KEYCODE_DAGGER_DOUBLE_CLICK = 3212 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: KEYCODE_DAGGER_LONG_PRESS = 3213 Difference: KEYCODE_DAGGER_LONG_PRESS = 3213 | api/@ohos.multimodalInput.keyCode.d.ts |
| Initial version changed | Class Name: infraredEmitter; API declaration: interface InfraredFrequency Difference: 12 | Class Name: infraredEmitter; API declaration: interface InfraredFrequency Difference: 15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| Initial version changed | Class Name: InfraredFrequency; API declaration: max: number; Difference: 12 | Class Name: InfraredFrequency; API declaration: max: number; Difference: 15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| Initial version changed | Class Name: InfraredFrequency; API declaration: min: number; Difference: 12 | Class Name: InfraredFrequency; API declaration: min: number; Difference: 15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| Initial version changed | Class Name: infraredEmitter; API declaration: function transmitInfrared(infraredFrequency: number, pattern: Array<number>): void; Difference: 12 | Class Name: infraredEmitter; API declaration: function transmitInfrared(infraredFrequency: number, pattern: Array<number>): void; Difference: 15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| Initial version changed | Class Name: infraredEmitter; API declaration: function getInfraredFrequencies(): Array<InfraredFrequency>; Difference: 12 | Class Name: infraredEmitter; API declaration: function getInfraredFrequencies(): Array<InfraredFrequency>; Difference: 15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
