---
title: "Enterprise Data Guard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisedataguardkit-5111
fileName: js-apidiff-enterprisedataguardkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Enterprise Data Guard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: SecurityLevel; API declaration: DEFAULT = -1 Difference: DEFAULT = -1 | api/@hms.pcService.fileGuard.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FileGuard; API declaration: openFileWrite(path: string): Promise<number>; Difference: openFileWrite(path: string): Promise<number>; | api/@hms.pcService.fileGuard.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FileGuard; API declaration: openFileWrite(path: string, callback: AsyncCallback<number>): void; Difference: openFileWrite(path: string, callback: AsyncCallback<number>): void; | api/@hms.pcService.fileGuard.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FileGuard; API declaration: setFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; Difference: setFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; | api/@hms.pcService.fileGuard.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FileGuard; API declaration: setFileCustomTag(path: string, tagList: Array<string>): Promise<void>; Difference: setFileCustomTag(path: string, tagList: Array<string>): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FileGuard; API declaration: unsetFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; Difference: unsetFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; | api/@hms.pcService.fileGuard.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FileGuard; API declaration: unsetFileCustomTag(path: string, tagList: Array<string>): Promise<void>; Difference: unsetFileCustomTag(path: string, tagList: Array<string>): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
