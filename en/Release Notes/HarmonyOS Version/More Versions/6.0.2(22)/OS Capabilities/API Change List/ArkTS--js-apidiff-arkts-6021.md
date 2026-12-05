---
title: "ArkTS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkts-6021
fileName: js-apidiff-arkts-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# ArkTS

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: taskpool; API declaration: function getTask(taskId: number, taskName?: string): Task \| undefined; Difference: function getTask(taskId: number, taskName?: string): Task \| undefined; | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: util; API declaration: interface AutoFinalizer Difference: interface AutoFinalizer | api/@ohos.util.d.ts |
| API added | NA | Class Name: AutoFinalizer; API declaration: onFinalization(heldValue: T): void; Difference: onFinalization(heldValue: T): void; | api/@ohos.util.d.ts |
| API added | NA | Class Name: util; API declaration: class AutoFinalizerCleaner Difference: class AutoFinalizerCleaner | api/@ohos.util.d.ts |
| API added | NA | Class Name: AutoFinalizerCleaner; API declaration: static register<T>(obj: AutoFinalizer<T>, heldValue: T): void; Difference: static register<T>(obj: AutoFinalizer<T>, heldValue: T): void; | api/@ohos.util.d.ts |
