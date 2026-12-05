---
title: "ArkTS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkts-6003
fileName: js-apidiff-arkts-6003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta3引入的API"
updated: "2026-11-30 09:44:17"
---
# ArkTS

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 删除错误码 | 类名：Array； API声明：static create<T>(arrayLength: number, initialValue: T): Array<T>; 差异内容：10200011 | 类名：Array； API声明：static create<T>(arrayLength: number, initialValue: T): Array<T>; 差异内容：NA | arkts/@arkts.collections.d.ets |
| 删除错误码 | 类名：Array； API声明：static from<T>(arrayLike: ArrayLike<T>): Array<T>; 差异内容：10200011 | 类名：Array； API声明：static from<T>(arrayLike: ArrayLike<T>): Array<T>; 差异内容：NA | arkts/@arkts.collections.d.ets |
| 删除错误码 | 类名：Array； API声明：static from<T>(iterable: Iterable<T>): Array<T>; 差异内容：10200011 | 类名：Array； API声明：static from<T>(iterable: Iterable<T>): Array<T>; 差异内容：NA | arkts/@arkts.collections.d.ets |
| 删除错误码 | 类名：Array； API声明：static from<T>(arrayLike: ArrayLike<T> \| Iterable<T>, mapFn: ArrayFromMapFn<T, T>): Array<T>; 差异内容：10200011 | 类名：Array； API声明：static from<T>(arrayLike: ArrayLike<T> \| Iterable<T>, mapFn: ArrayFromMapFn<T, T>): Array<T>; 差异内容：NA | arkts/@arkts.collections.d.ets |
| 删除错误码 | 类名：Array； API声明：static from<U, T>(arrayLike: ArrayLike<U> \| Iterable<U>, mapFn: ArrayFromMapFn<U, T>): Array<T>; 差异内容：10200011 | 类名：Array； API声明：static from<U, T>(arrayLike: ArrayLike<U> \| Iterable<U>, mapFn: ArrayFromMapFn<U, T>): Array<T>; 差异内容：NA | arkts/@arkts.collections.d.ets |
| 删除错误码 | 类名：Array； API声明：lastIndexOf(searchElement: T, fromIndex?: number): number; 差异内容：10200001 | 类名：Array； API声明：lastIndexOf(searchElement: T, fromIndex?: number): number; 差异内容：NA | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Int8Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Int8Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Uint8ClampedArray； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Uint8ClampedArray； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Uint8Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Uint8Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Int16Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Int16Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Uint16Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Uint16Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Int32Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Int32Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Uint32Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Uint32Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 错误码变更 | 类名：Float32Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200001,10200011 | 类名：Float32Array； API声明：lastIndexOf(searchElement: number, fromIndex?: number): number; 差异内容：10200011,10200201 | arkts/@arkts.collections.d.ets |
| 新增API | NA | 类名：ThreadWorkerPriority； API声明：DEADLINE = 4 差异内容：DEADLINE = 4 | api/@ohos.worker.d.ts |
| 新增API | NA | 类名：ThreadWorkerPriority； API声明：VIP = 5 差异内容：VIP = 5 | api/@ohos.worker.d.ts |
