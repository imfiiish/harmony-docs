---
title: "ArkTS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkts-b060
fileName: js-apidiff-arkts-b060
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta5引入的API"
updated: "2026-11-30 09:44:31"
---
# ArkTS

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：TextDecoder； API声明：decodeWithStream(input: Uint8Array, options?: DecodeWithStreamOptions): string; 差异内容：NA | 类名：TextDecoder； API声明：decodeWithStream(input: Uint8Array, options?: DecodeWithStreamOptions): string; 差异内容：12 | api/@ohos.util.d.ts |
| 错误码变更 | 类名：taskpool； API声明：function executeDelayed(delayTime: number, task: Task, priority?: Priority): Promise<Object>; 差异内容：10200028,10200051,401 | 类名：taskpool； API声明：function executeDelayed(delayTime: number, task: Task, priority?: Priority): Promise<Object>; 差异内容：10200006,10200014,10200028,10200051,401 | api/@ohos.taskpool.d.ts |
| 新增API | NA | 类名：util； API声明： interface DecodeToStringOptions 差异内容： interface DecodeToStringOptions | api/@ohos.util.d.ts |
| 新增API | NA | 类名：DecodeToStringOptions； API声明：stream?: boolean; 差异内容：stream?: boolean; | api/@ohos.util.d.ts |
| 新增API | NA | 类名：TextDecoder； API声明：decodeToString(input: Uint8Array, options?: DecodeToStringOptions): string; 差异内容：decodeToString(input: Uint8Array, options?: DecodeToStringOptions): string; | api/@ohos.util.d.ts |
| 新增API | NA | 类名：utils； API声明：function isSendable(value: Object \| null \| undefined): boolean; 差异内容：function isSendable(value: Object \| null \| undefined): boolean; | arkts/@arkts.utils.d.ets |
