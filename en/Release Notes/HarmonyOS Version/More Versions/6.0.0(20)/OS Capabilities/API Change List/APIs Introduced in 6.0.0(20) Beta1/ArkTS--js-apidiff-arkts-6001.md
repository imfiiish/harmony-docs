---
title: "ArkTS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkts-6001
fileName: js-apidiff-arkts-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkTS

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace fastbuffer Difference: declare namespace fastbuffer | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: type BufferEncoding = 'ascii' \| 'utf8' \| 'utf-8' \| 'utf16le' \| 'ucs2' \| 'ucs-2' \| 'base64' \| 'base64url' \| 'latin1' \| 'binary' \| 'hex'; Difference: type BufferEncoding = 'ascii' \| 'utf8' \| 'utf-8' \| 'utf16le' \| 'ucs2' \| 'ucs-2' \| 'base64' \| 'base64url' \| 'latin1' \| 'binary' \| 'hex'; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: interface TypedArray Difference: interface TypedArray | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function alloc(size: number, fill?: string \| FastBuffer \| number, encoding?: BufferEncoding): FastBuffer; Difference: function alloc(size: number, fill?: string \| FastBuffer \| number, encoding?: BufferEncoding): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function allocUninitializedFromPool(size: number): FastBuffer; Difference: function allocUninitializedFromPool(size: number): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function allocUninitialized(size: number): FastBuffer; Difference: function allocUninitialized(size: number): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function byteLength(value: string \| FastBuffer \| TypedArray \| DataView \| ArrayBuffer \| SharedArrayBuffer, encoding?: BufferEncoding): number; Difference: function byteLength(value: string \| FastBuffer \| TypedArray \| DataView \| ArrayBuffer \| SharedArrayBuffer, encoding?: BufferEncoding): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function concat(list: FastBuffer[] \| Uint8Array[], totalLength?: number): FastBuffer; Difference: function concat(list: FastBuffer[] \| Uint8Array[], totalLength?: number): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function from(array: number[]): FastBuffer; Difference: function from(array: number[]): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function from(arrayBuffer: ArrayBuffer \| SharedArrayBuffer, byteOffset?: number, length?: number): FastBuffer; Difference: function from(arrayBuffer: ArrayBuffer \| SharedArrayBuffer, byteOffset?: number, length?: number): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function from(buffer: FastBuffer \| Uint8Array): FastBuffer; Difference: function from(buffer: FastBuffer \| Uint8Array): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function from(value: string, encoding?: BufferEncoding): FastBuffer; Difference: function from(value: string, encoding?: BufferEncoding): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function isBuffer(obj: Object): boolean; Difference: function isBuffer(obj: Object): boolean; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function isEncoding(encoding: string): boolean; Difference: function isEncoding(encoding: string): boolean; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function compare(buf1: FastBuffer \| Uint8Array, buf2: FastBuffer \| Uint8Array): -1 \| 0 \| 1; Difference: function compare(buf1: FastBuffer \| Uint8Array, buf2: FastBuffer \| Uint8Array): -1 \| 0 \| 1; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: function transcode(source: FastBuffer \| Uint8Array, fromEnc: string, toEnc: string): FastBuffer; Difference: function transcode(source: FastBuffer \| Uint8Array, fromEnc: string, toEnc: string): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: fastbuffer; API declaration: class FastBuffer Difference: class FastBuffer | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: length: number; Difference: length: number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: buffer: ArrayBuffer; Difference: buffer: ArrayBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: byteOffset: number; Difference: byteOffset: number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: fill(value: string \| FastBuffer \| Uint8Array \| number, offset?: number, end?: number, encoding?: BufferEncoding): FastBuffer; Difference: fill(value: string \| FastBuffer \| Uint8Array \| number, offset?: number, end?: number, encoding?: BufferEncoding): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: compare(target: FastBuffer \| Uint8Array, targetStart?: number, targetEnd?: number, sourceStart?: number, sourceEnd?: number): -1 \| 0 \| 1; Difference: compare(target: FastBuffer \| Uint8Array, targetStart?: number, targetEnd?: number, sourceStart?: number, sourceEnd?: number): -1 \| 0 \| 1; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: copy(target: FastBuffer \| Uint8Array, targetStart?: number, sourceStart?: number, sourceEnd?: number): number; Difference: copy(target: FastBuffer \| Uint8Array, targetStart?: number, sourceStart?: number, sourceEnd?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: equals(otherBuffer: Uint8Array \| FastBuffer): boolean; Difference: equals(otherBuffer: Uint8Array \| FastBuffer): boolean; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: includes(value: string \| number \| FastBuffer \| Uint8Array, byteOffset?: number, encoding?: BufferEncoding): boolean; Difference: includes(value: string \| number \| FastBuffer \| Uint8Array, byteOffset?: number, encoding?: BufferEncoding): boolean; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: indexOf(value: string \| number \| FastBuffer \| Uint8Array, byteOffset?: number, encoding?: BufferEncoding): number; Difference: indexOf(value: string \| number \| FastBuffer \| Uint8Array, byteOffset?: number, encoding?: BufferEncoding): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: keys(): IterableIterator<number>; Difference: keys(): IterableIterator<number>; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: values(): IterableIterator<number>; Difference: values(): IterableIterator<number>; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: entries(): IterableIterator<[ number, number ]>; Difference: entries(): IterableIterator<[ number, number ]>; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: lastIndexOf(value: string \| number \| FastBuffer \| Uint8Array, byteOffset?: number, encoding?: BufferEncoding): number; Difference: lastIndexOf(value: string \| number \| FastBuffer \| Uint8Array, byteOffset?: number, encoding?: BufferEncoding): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readBigInt64BE(offset?: number): bigint; Difference: readBigInt64BE(offset?: number): bigint; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readBigInt64LE(offset?: number): bigint; Difference: readBigInt64LE(offset?: number): bigint; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readBigUInt64BE(offset?: number): bigint; Difference: readBigUInt64BE(offset?: number): bigint; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readBigUInt64LE(offset?: number): bigint; Difference: readBigUInt64LE(offset?: number): bigint; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readDoubleBE(offset?: number): number; Difference: readDoubleBE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readDoubleLE(offset?: number): number; Difference: readDoubleLE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readFloatBE(offset?: number): number; Difference: readFloatBE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readFloatLE(offset?: number): number; Difference: readFloatLE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readInt8(offset?: number): number; Difference: readInt8(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readInt16BE(offset?: number): number; Difference: readInt16BE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readInt16LE(offset?: number): number; Difference: readInt16LE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readInt32BE(offset?: number): number; Difference: readInt32BE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readInt32LE(offset?: number): number; Difference: readInt32LE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readIntBE(offset: number, byteLength: number): number; Difference: readIntBE(offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readIntLE(offset: number, byteLength: number): number; Difference: readIntLE(offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readUInt8(offset?: number): number; Difference: readUInt8(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readUInt16BE(offset?: number): number; Difference: readUInt16BE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readUInt16LE(offset?: number): number; Difference: readUInt16LE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readUInt32BE(offset?: number): number; Difference: readUInt32BE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readUInt32LE(offset?: number): number; Difference: readUInt32LE(offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readUIntBE(offset: number, byteLength: number): number; Difference: readUIntBE(offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: readUIntLE(offset: number, byteLength: number): number; Difference: readUIntLE(offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: subarray(start?: number, end?: number): FastBuffer; Difference: subarray(start?: number, end?: number): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: swap16(): FastBuffer; Difference: swap16(): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: swap32(): FastBuffer; Difference: swap32(): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: swap64(): FastBuffer; Difference: swap64(): FastBuffer; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: toJSON(): Object; Difference: toJSON(): Object; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: toString(encoding?: string, start?: number, end?: number): string; Difference: toString(encoding?: string, start?: number, end?: number): string; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: write(str: string, offset?: number, length?: number, encoding?: string): number; Difference: write(str: string, offset?: number, length?: number, encoding?: string): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeBigInt64BE(value: bigint, offset?: number): number; Difference: writeBigInt64BE(value: bigint, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeBigInt64LE(value: bigint, offset?: number): number; Difference: writeBigInt64LE(value: bigint, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeBigUInt64BE(value: bigint, offset?: number): number; Difference: writeBigUInt64BE(value: bigint, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeBigUInt64LE(value: bigint, offset?: number): number; Difference: writeBigUInt64LE(value: bigint, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeDoubleBE(value: number, offset?: number): number; Difference: writeDoubleBE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeDoubleLE(value: number, offset?: number): number; Difference: writeDoubleLE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeFloatBE(value: number, offset?: number): number; Difference: writeFloatBE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeFloatLE(value: number, offset?: number): number; Difference: writeFloatLE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeInt8(value: number, offset?: number): number; Difference: writeInt8(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeInt16BE(value: number, offset?: number): number; Difference: writeInt16BE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeInt16LE(value: number, offset?: number): number; Difference: writeInt16LE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeInt32BE(value: number, offset?: number): number; Difference: writeInt32BE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeInt32LE(value: number, offset?: number): number; Difference: writeInt32LE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeIntBE(value: number, offset: number, byteLength: number): number; Difference: writeIntBE(value: number, offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeIntLE(value: number, offset: number, byteLength: number): number; Difference: writeIntLE(value: number, offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeUInt8(value: number, offset?: number): number; Difference: writeUInt8(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeUInt16BE(value: number, offset?: number): number; Difference: writeUInt16BE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeUInt16LE(value: number, offset?: number): number; Difference: writeUInt16LE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeUInt32BE(value: number, offset?: number): number; Difference: writeUInt32BE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeUInt32LE(value: number, offset?: number): number; Difference: writeUInt32LE(value: number, offset?: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeUIntBE(value: number, offset: number, byteLength: number): number; Difference: writeUIntBE(value: number, offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: FastBuffer; API declaration: writeUIntLE(value: number, offset: number, byteLength: number): number; Difference: writeUIntLE(value: number, offset: number, byteLength: number): number; | api/@ohos.fastbuffer.d.ts |
| API added | NA | Class Name: taskpool; API declaration: interface TaskResult Difference: interface TaskResult | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: TaskResult; API declaration: result?: Object; Difference: result?: Object; | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: TaskResult; API declaration: error?: Error \| Object; Difference: error?: Error \| Object; | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: util; API declaration: function getMainThreadStackTrace(): string; Difference: function getMainThreadStackTrace(): string; | api/@ohos.util.d.ts |
| API added | NA | Class Name: xml; API declaration: class XmlDynamicSerializer Difference: class XmlDynamicSerializer | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: setAttributes(name: string, value: string): void; Difference: setAttributes(name: string, value: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: addEmptyElement(name: string): void; Difference: addEmptyElement(name: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: setDeclaration(): void; Difference: setDeclaration(): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: startElement(name: string): void; Difference: startElement(name: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: endElement(): void; Difference: endElement(): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: setNamespace(prefix: string, namespace: string): void; Difference: setNamespace(prefix: string, namespace: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: setComment(text: string): void; Difference: setComment(text: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: setCdata(text: string): void; Difference: setCdata(text: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: setText(text: string): void; Difference: setText(text: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: setDocType(text: string): void; Difference: setDocType(text: string): void; | api/@ohos.xml.d.ts |
| API added | NA | Class Name: XmlDynamicSerializer; API declaration: getOutput(): ArrayBuffer; Difference: getOutput(): ArrayBuffer; | api/@ohos.xml.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.fastbuffer.d.ts Difference: ArkTS | api/@ohos.fastbuffer.d.ts |
