---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corefilekit-7002
fileName: js-apidiff-corefilekit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Core File Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：Environment； API declaration：function getUserDownloadDir(): string; Difference：NA | Class Name：Environment； API declaration：function getUserDownloadDir(): string; Difference：201 | api/@ohos.file.environment.d.ts |
| Error code added | Class Name：Environment； API declaration：function getUserDesktopDir(): string; Difference：NA | Class Name：Environment； API declaration：function getUserDesktopDir(): string; Difference：201 | api/@ohos.file.environment.d.ts |
| Error code added | Class Name：Environment； API declaration：function getUserDocumentDir(): string; Difference：NA | Class Name：Environment； API declaration：function getUserDocumentDir(): string; Difference：201 | api/@ohos.file.environment.d.ts |
| Permission changed | Class Name：Environment； API declaration：function getUserDownloadDir(): string; Difference：NA | Class Name：Environment； API declaration：function getUserDownloadDir(): string; Difference：ohos.permission.READ_WRITE_DOWNLOAD_DIRECTORY [since 11 - 11] | api/@ohos.file.environment.d.ts |
| Permission changed | Class Name：Environment； API declaration：function getUserDesktopDir(): string; Difference：NA | Class Name：Environment； API declaration：function getUserDesktopDir(): string; Difference：ohos.permission.READ_WRITE_DESKTOP_DIRECTORY [since 11 - 11] | api/@ohos.file.environment.d.ts |
| Permission changed | Class Name：Environment； API declaration：function getUserDocumentDir(): string; Difference：NA | Class Name：Environment； API declaration：function getUserDocumentDir(): string; Difference：ohos.permission.READ_WRITE_DOCUMENTS_DIRECTORY [since 11 - 11] | api/@ohos.file.environment.d.ts |
| API added | NA | Class Name：CloudFileCache； API declaration：getCachedTotalSize(): Promise<number>; Difference：getCachedTotalSize(): Promise<number>; | api/@ohos.file.cloudSync.d.ts |
| API added | NA | Class Name：CloudFileCache； API declaration：cleanAllFileCache(): Promise<void>; Difference：cleanAllFileCache(): Promise<void>; | api/@ohos.file.cloudSync.d.ts |
| API added | NA | Class Name：global； API declaration：declare function mmap(file: number \| File, mode: MappingMode, offset: number, size: number): Promise<FileMapping>; Difference：declare function mmap(file: number \| File, mode: MappingMode, offset: number, size: number): Promise<FileMapping>; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：global； API declaration：declare function mmapSync(file: number \| File, mode: MappingMode, offset: number, size: number): FileMapping; Difference：declare function mmapSync(file: number \| File, mode: MappingMode, offset: number, size: number): FileMapping; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：global； API declaration：declare interface FileMapping Difference：declare interface FileMapping | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：setPosition(position: number): void; Difference：setPosition(position: number): void; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：getPosition(): number; Difference：getPosition(): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：capacity(): number; Difference：capacity(): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：setLimit(limit: number): void; Difference：setLimit(limit: number): void; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：getLimit(): number; Difference：getLimit(): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：flip(): void; Difference：flip(): void; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：remaining(): number; Difference：remaining(): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：read(buffer: ArrayBuffer, length?: number): number; Difference：read(buffer: ArrayBuffer, length?: number): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：read(position: number, buffer: ArrayBuffer, length?: number): number; Difference：read(position: number, buffer: ArrayBuffer, length?: number): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：write(data: ArrayBuffer, length?: number): number; Difference：write(data: ArrayBuffer, length?: number): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：write(position: number, data: ArrayBuffer, length?: number): number; Difference：write(position: number, data: ArrayBuffer, length?: number): number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：msync(): Promise<void>; Difference：msync(): Promise<void>; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：msync(position: number, length: number): Promise<void>; Difference：msync(position: number, length: number): Promise<void>; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：msyncSync(): void; Difference：msyncSync(): void; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：msyncSync(position: number, length: number): void; Difference：msyncSync(position: number, length: number): void; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：unmap(): Promise<void>; Difference：unmap(): Promise<void>; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileMapping； API declaration：unmapSync(): void; Difference：unmapSync(): void; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum MappingMode Difference：declare enum MappingMode | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：MappingMode； API declaration：READ_ONLY = 0 Difference：READ_ONLY = 0 | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：MappingMode； API declaration：READ_WRITE = 1 Difference：READ_WRITE = 1 | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：MappingMode； API declaration：PRIVATE = 2 Difference：PRIVATE = 2 | api/@ohos.file.fs.d.ts |
