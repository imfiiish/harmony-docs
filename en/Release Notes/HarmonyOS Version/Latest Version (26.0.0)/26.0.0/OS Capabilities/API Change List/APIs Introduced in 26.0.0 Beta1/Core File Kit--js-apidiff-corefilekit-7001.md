---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corefilekit-7001
fileName: js-apidiff-corefilekit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Core File Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：OpenMode； API declaration：const UNCACHE = 0o10000000000; Difference：const UNCACHE = 0o10000000000; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：global； API declaration：declare function listFileExt(path: string, options?: ListFileExtOptions): Promise<string[]>; Difference：declare function listFileExt(path: string, options?: ListFileExtOptions): Promise<string[]>; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：global； API declaration：declare function listFileExtSync(path: string, options?: ListFileExtOptions): string[]; Difference：declare function listFileExtSync(path: string, options?: ListFileExtOptions): string[]; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：global； API declaration：export interface FileFilter Difference：export interface FileFilter | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：FileFilter； API declaration：filter(name: string): boolean; Difference：filter(name: string): boolean; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：global； API declaration：export interface ListFileExtOptions Difference：export interface ListFileExtOptions | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：ListFileExtOptions； API declaration：recursion?: boolean; Difference：recursion?: boolean; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：ListFileExtOptions； API declaration：listNum?: number; Difference：listNum?: number; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：ListFileExtOptions； API declaration：fileFilter?: FileFilter; Difference：fileFilter?: FileFilter; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name：DocumentSelectOptions； API declaration：allowsMulFolderSelection?: boolean; Difference：allowsMulFolderSelection?: boolean; | api/@ohos.file.picker.d.ts |
