---
title: "Input Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-inputkit-7001
fileName: js-apidiff-inputkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Input Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace inputEventClient Difference：declare namespace inputEventClient | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：inputEventClient； API declaration：interface KeyboardController Difference：interface KeyboardController | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：KeyboardController； API declaration：pressKey(keyCode: KeyCode): Promise<void>; Difference：pressKey(keyCode: KeyCode): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：KeyboardController； API declaration：releaseKey(keyCode: KeyCode): Promise<void>; Difference：releaseKey(keyCode: KeyCode): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：inputEventClient； API declaration：function createKeyboardController(): Promise<KeyboardController>; Difference：function createKeyboardController(): Promise<KeyboardController>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：inputEventClient； API declaration：interface MouseController Difference：interface MouseController | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：MouseController； API declaration：moveTo(displayId: number, displayX: number, displayY: number): Promise<void>; Difference：moveTo(displayId: number, displayX: number, displayY: number): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：MouseController； API declaration：pressButton(button: Button): Promise<void>; Difference：pressButton(button: Button): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：MouseController； API declaration：releaseButton(button: Button): Promise<void>; Difference：releaseButton(button: Button): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：MouseController； API declaration：beginAxis(axis: Axis, value: number): Promise<void>; Difference：beginAxis(axis: Axis, value: number): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：MouseController； API declaration：updateAxis(axis: Axis, value: number): Promise<void>; Difference：updateAxis(axis: Axis, value: number): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：MouseController； API declaration：endAxis(axis: Axis): Promise<void>; Difference：endAxis(axis: Axis): Promise<void>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：inputEventClient； API declaration：function createMouseController(): Promise<MouseController>; Difference：function createMouseController(): Promise<MouseController>; | api/@ohos.multimodalInput.inputEventClient.d.ts |
| API added | NA | Class Name：KeyCode； API declaration：KEYCODE_MOUSE_ASSISTANT = 2732 Difference：KEYCODE_MOUSE_ASSISTANT = 2732 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name：KeyCode； API declaration：KEYCODE_MOUSE_INTELLIGENCE_SELECTION = 2733 Difference：KEYCODE_MOUSE_INTELLIGENCE_SELECTION = 2733 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name：KeyCode； API declaration：KEYCODE_AOD_SINGLE_CLICK = 2740 Difference：KEYCODE_AOD_SINGLE_CLICK = 2740 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name：KeyCode； API declaration：KEYCODE_XKEY = 3232 Difference：KEYCODE_XKEY = 3232 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name：KeyCode； API declaration：KEYCODE_FINGERPRINT_SLIDE_UP = 3233 Difference：KEYCODE_FINGERPRINT_SLIDE_UP = 3233 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name：KeyCode； API declaration：KEYCODE_FINGERPRINT_SLIDE_DOWN = 3234 Difference：KEYCODE_FINGERPRINT_SLIDE_DOWN = 3234 | api/@ohos.multimodalInput.keyCode.d.ts |
| API added | NA | Class Name：Action； API declaration：PULL_DOWN = 4 Difference：PULL_DOWN = 4 | api/@ohos.multimodalInput.touchEvent.d.ts |
| API added | NA | Class Name：Action； API declaration：PULL_MOVE = 5 Difference：PULL_MOVE = 5 | api/@ohos.multimodalInput.touchEvent.d.ts |
| API added | NA | Class Name：Action； API declaration：PULL_UP = 6 Difference：PULL_UP = 6 | api/@ohos.multimodalInput.touchEvent.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@ohos.multimodalInput.inputEventClient.d.ts Difference：InputKit | api/@ohos.multimodalInput.inputEventClient.d.ts |
