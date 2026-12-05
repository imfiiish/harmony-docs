---
title: "ArkTS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkts-6021
fileName: js-apidiff-arkts-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# ArkTS

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：taskpool； API声明：function getTask(taskId: number, taskName?: string): Task \| undefined; 差异内容：function getTask(taskId: number, taskName?: string): Task \| undefined; | api/@ohos.taskpool.d.ts |
| 新增API | NA | 类名：util； API声明：interface AutoFinalizer 差异内容：interface AutoFinalizer | api/@ohos.util.d.ts |
| 新增API | NA | 类名：AutoFinalizer； API声明：onFinalization(heldValue: T): void; 差异内容：onFinalization(heldValue: T): void; | api/@ohos.util.d.ts |
| 新增API | NA | 类名：util； API声明：class AutoFinalizerCleaner 差异内容：class AutoFinalizerCleaner | api/@ohos.util.d.ts |
| 新增API | NA | 类名：AutoFinalizerCleaner； API声明：static register<T>(obj: AutoFinalizer<T>, heldValue: T): void; 差异内容：static register<T>(obj: AutoFinalizer<T>, heldValue: T): void; | api/@ohos.util.d.ts |
