---
title: "ArkTS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkts-6101
fileName: js-apidiff-arkts-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkTS

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: Readable; API declaration: push(chunk: Uint8Array \| string \| null, encoding?: string): boolean; Difference: 401 | Class Name: Readable; API declaration: push(chunk: Uint8Array \| string \| undefined \| null, encoding?: string): boolean; Difference: NA | api/@ohos.util.stream.d.ts |
| Function changed | Class Name: Readable; API declaration: push(chunk: Uint8Array \| string \| null, encoding?: string): boolean; Difference: chunk: Uint8Array \| string \| null | Class Name: Readable; API declaration: push(chunk: Uint8Array \| string \| undefined \| null, encoding?: string): boolean; Difference: chunk: Uint8Array \| string \| undefined \| null | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Blob; API declaration: get size(): number; Difference: get size(): number; | api/@ohos.buffer.d.ts |
| API added | NA | Class Name: Blob; API declaration: get type(): string; Difference: get type(): string; | api/@ohos.buffer.d.ts |
| API added | NA | Class Name: global; API declaration: export type ArrayListComparatorFn<T> = (firstValue: T, secondValue: T) => number; Difference: export type ArrayListComparatorFn<T> = (firstValue: T, secondValue: T) => number; | api/@ohos.util.ArrayList.d.ts |
| API added | NA | Class Name: global; API declaration: export type ListComparatorFn<T> = (firstValue: T, secondValue: T) => number; Difference: export type ListComparatorFn<T> = (firstValue: T, secondValue: T) => number; | api/@ohos.util.List.d.ts |
| API added | NA | Class Name: Writable; API declaration: get writableObjectMode(): boolean; Difference: get writableObjectMode(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Writable; API declaration: get writableHighWatermark(): number; Difference: get writableHighWatermark(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Writable; API declaration: get writable(): boolean; Difference: get writable(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Writable; API declaration: get writableLength(): number; Difference: get writableLength(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Writable; API declaration: get writableCorked(): number; Difference: get writableCorked(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Writable; API declaration: get writableEnded(): boolean; Difference: get writableEnded(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Writable; API declaration: get writableFinished(): boolean; Difference: get writableFinished(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Readable; API declaration: get readableObjectMode(): boolean; Difference: get readableObjectMode(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Readable; API declaration: get readable(): boolean; Difference: get readable(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Readable; API declaration: get readableHighWatermark(): number; Difference: get readableHighWatermark(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Readable; API declaration: get readableFlowing(): boolean \| null; Difference: get readableFlowing(): boolean \| null; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Readable; API declaration: get readableLength(): number; Difference: get readableLength(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Readable; API declaration: get readableEncoding(): string \| null; Difference: get readableEncoding(): string \| null; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Readable; API declaration: get readableEnded(): boolean; Difference: get readableEnded(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Duplex; API declaration: get writableObjectMode(): boolean; Difference: get writableObjectMode(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Duplex; API declaration: get writableHighWatermark(): number; Difference: get writableHighWatermark(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Duplex; API declaration: get writable(): boolean; Difference: get writable(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Duplex; API declaration: get writableLength(): number; Difference: get writableLength(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Duplex; API declaration: get writableCorked(): number; Difference: get writableCorked(): number; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Duplex; API declaration: get writableEnded(): boolean; Difference: get writableEnded(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Duplex; API declaration: get writableFinished(): boolean; Difference: get writableFinished(): boolean; | api/@ohos.util.stream.d.ts |
| API added | NA | Class Name: Decimal; API declaration: get e(): number; Difference: get e(): number; | arkts/@arkts.math.Decimal.d.ets |
| API added | NA | Class Name: Decimal; API declaration: get s(): number; Difference: get s(): number; | arkts/@arkts.math.Decimal.d.ets |
| API added | NA | Class Name: ConvertXML; API declaration: largeConvertToJSObject(xml: string, options?: ConvertOptions): Object; Difference: largeConvertToJSObject(xml: string, options?: ConvertOptions): Object; | api/@ohos.convertxml.d.ts |
| API added | NA | Class Name: util; API declaration: class ArkTSVM Difference: class ArkTSVM | api/@ohos.util.d.ts |
| API added | NA | Class Name: ArkTSVM; API declaration: static setMultithreadingDetectionEnabled(enabled: boolean): void; Difference: static setMultithreadingDetectionEnabled(enabled: boolean): void; | api/@ohos.util.d.ts |
| API deleted | Class Name: Blob; API declaration: size: number; Difference: size: number; | NA | api/@ohos.buffer.d.ts |
| API deleted | Class Name: Blob; API declaration: type: string; Difference: type: string; | NA | api/@ohos.buffer.d.ts |
| API deleted | Class Name: Writable; API declaration: readonly writableObjectMode: boolean; Difference: readonly writableObjectMode: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Writable; API declaration: readonly writableHighWatermark: number; Difference: readonly writableHighWatermark: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Writable; API declaration: readonly writable: boolean; Difference: readonly writable: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Writable; API declaration: readonly writableLength: number; Difference: readonly writableLength: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Writable; API declaration: readonly writableCorked: number; Difference: readonly writableCorked: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Writable; API declaration: readonly writableEnded: boolean; Difference: readonly writableEnded: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Writable; API declaration: readonly writableFinished: boolean; Difference: readonly writableFinished: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Readable; API declaration: readonly readableObjectMode: boolean; Difference: readonly readableObjectMode: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Readable; API declaration: readonly readable: boolean; Difference: readonly readable: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Readable; API declaration: readonly readableHighWatermark: number; Difference: readonly readableHighWatermark: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Readable; API declaration: readonly readableFlowing: boolean \| null; Difference: readonly readableFlowing: boolean \| null; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Readable; API declaration: readonly readableLength: number; Difference: readonly readableLength: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Readable; API declaration: readonly readableEncoding: string \| null; Difference: readonly readableEncoding: string \| null; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Readable; API declaration: readonly readableEnded: boolean; Difference: readonly readableEnded: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Duplex; API declaration: readonly writableObjectMode: boolean; Difference: readonly writableObjectMode: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Duplex; API declaration: readonly writableHighWatermark: number; Difference: readonly writableHighWatermark: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Duplex; API declaration: readonly writable: boolean; Difference: readonly writable: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Duplex; API declaration: readonly writableLength: number; Difference: readonly writableLength: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Duplex; API declaration: readonly writableCorked: number; Difference: readonly writableCorked: number; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Duplex; API declaration: readonly writableEnded: boolean; Difference: readonly writableEnded: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Duplex; API declaration: readonly writableFinished: boolean; Difference: readonly writableFinished: boolean; | NA | api/@ohos.util.stream.d.ts |
| API deleted | Class Name: Decimal; API declaration: readonly e: number; Difference: readonly e: number; | NA | arkts/@arkts.math.Decimal.d.ets |
| API deleted | Class Name: Decimal; API declaration: readonly s: number; Difference: readonly s: number; | NA | arkts/@arkts.math.Decimal.d.ets |
| Function changed | Class Name: ArrayList; API declaration: sort(comparator?: (firstValue: T, secondValue: T) => number): void; Difference: comparator?: (firstValue: T, secondValue: T) => number | Class Name: ArrayList; API declaration: sort(comparator?: ArrayListComparatorFn<T>): void; Difference: comparator?: ArrayListComparatorFn<T> | api/@ohos.util.ArrayList.d.ts |
| Function changed | Class Name: List; API declaration: sort(comparator: (firstValue: T, secondValue: T) => number): void; Difference: comparator: (firstValue: T, secondValue: T) => number | Class Name: List; API declaration: sort(comparator: ListComparatorFn<T>): void; Difference: comparator: ListComparatorFn<T> | api/@ohos.util.List.d.ts |
