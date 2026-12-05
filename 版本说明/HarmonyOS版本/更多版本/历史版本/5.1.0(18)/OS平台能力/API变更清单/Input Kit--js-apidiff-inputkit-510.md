---
title: "Input Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-inputkit-510
fileName: js-apidiff-inputkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:20"
---
# Input Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：pointer； API声明：function setPointerVisible(visible: boolean, callback: AsyncCallback<void>): void; 差异内容：NA | 类名：pointer； API声明：function setPointerVisible(visible: boolean, callback: AsyncCallback<void>): void; 差异内容：801 | api/@ohos.multimodalInput.pointer.d.ts |
| 新增错误码 | 类名：pointer； API声明：function setPointerVisible(visible: boolean): Promise<void>; 差异内容：NA | 类名：pointer； API声明：function setPointerVisible(visible: boolean): Promise<void>; 差异内容：801 | api/@ohos.multimodalInput.pointer.d.ts |
| 新增API | NA | 类名：PointerStyle； API声明：MIDDLE_BTN_EAST_WEST 差异内容：MIDDLE_BTN_EAST_WEST | api/@ohos.multimodalInput.pointer.d.ts |
| 新增API | NA | 类名：KeyCode； API声明：KEYCODE_DAGGER_CLICK = 3211 差异内容：KEYCODE_DAGGER_CLICK = 3211 | api/@ohos.multimodalInput.keyCode.d.ts |
| 新增API | NA | 类名：KeyCode； API声明：KEYCODE_DAGGER_DOUBLE_CLICK = 3212 差异内容：KEYCODE_DAGGER_DOUBLE_CLICK = 3212 | api/@ohos.multimodalInput.keyCode.d.ts |
| 新增API | NA | 类名：KeyCode； API声明：KEYCODE_DAGGER_LONG_PRESS = 3213 差异内容：KEYCODE_DAGGER_LONG_PRESS = 3213 | api/@ohos.multimodalInput.keyCode.d.ts |
| 起始版本有变化 | 类名：infraredEmitter； API声明：interface InfraredFrequency 差异内容：12 | 类名：infraredEmitter； API声明：interface InfraredFrequency 差异内容：15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| 起始版本有变化 | 类名：InfraredFrequency； API声明：max: number; 差异内容：12 | 类名：InfraredFrequency； API声明：max: number; 差异内容：15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| 起始版本有变化 | 类名：InfraredFrequency； API声明：min: number; 差异内容：12 | 类名：InfraredFrequency； API声明：min: number; 差异内容：15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| 起始版本有变化 | 类名：infraredEmitter； API声明：function transmitInfrared(infraredFrequency: number, pattern: Array<number>): void; 差异内容：12 | 类名：infraredEmitter； API声明：function transmitInfrared(infraredFrequency: number, pattern: Array<number>): void; 差异内容：15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
| 起始版本有变化 | 类名：infraredEmitter； API声明：function getInfraredFrequencies(): Array<InfraredFrequency>; 差异内容：12 | 类名：infraredEmitter； API声明：function getInfraredFrequencies(): Array<InfraredFrequency>; 差异内容：15 | api/@ohos.multimodalInput.infraredEmitter.d.ts |
