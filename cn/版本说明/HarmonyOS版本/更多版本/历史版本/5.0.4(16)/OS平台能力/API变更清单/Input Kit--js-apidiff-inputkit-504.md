---
title: "Input Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-inputkit-504
fileName: js-apidiff-inputkit-504
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.4(16) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:17"
---
# Input Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：inputConsumer； API声明： interface KeyPressedConfig 差异内容： interface KeyPressedConfig | api/@ohos.multimodalInput.inputConsumer.d.ts |
| 新增API | NA | 类名：KeyPressedConfig； API声明：key: number; 差异内容：key: number; | api/@ohos.multimodalInput.inputConsumer.d.ts |
| 新增API | NA | 类名：KeyPressedConfig； API声明：action: number; 差异内容：action: number; | api/@ohos.multimodalInput.inputConsumer.d.ts |
| 新增API | NA | 类名：KeyPressedConfig； API声明：isRepeat: boolean; 差异内容：isRepeat: boolean; | api/@ohos.multimodalInput.inputConsumer.d.ts |
| 新增API | NA | 类名：inputConsumer； API声明：function on(type: 'keyPressed', options: KeyPressedConfig, callback: Callback<KeyEvent>): void; 差异内容：function on(type: 'keyPressed', options: KeyPressedConfig, callback: Callback<KeyEvent>): void; | api/@ohos.multimodalInput.inputConsumer.d.ts |
| 新增API | NA | 类名：inputConsumer； API声明：function off(type: 'keyPressed', callback?: Callback<KeyEvent>): void; 差异内容：function off(type: 'keyPressed', callback?: Callback<KeyEvent>): void; | api/@ohos.multimodalInput.inputConsumer.d.ts |
