---
title: "Enterprise Data Guard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-enterprisedataguardkit-5111
fileName: js-apidiff-enterprisedataguardkit-5111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.1(19) > OS平台能力 > API变更清单 > 5.1.1(19) Beta1引入的API"
updated: "2026-11-30 09:44:38"
---
# Enterprise Data Guard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：SecurityLevel； API声明：DEFAULT = -1 差异内容：DEFAULT = -1 | api/@hms.pcService.fileGuard.d.ts |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：FileGuard； API声明：openFileWrite(path: string): Promise<number>; 差异内容：openFileWrite(path: string): Promise<number>; | api/@hms.pcService.fileGuard.d.ts |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：FileGuard； API声明：openFileWrite(path: string, callback: AsyncCallback<number>): void; 差异内容：openFileWrite(path: string, callback: AsyncCallback<number>): void; | api/@hms.pcService.fileGuard.d.ts |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：FileGuard； API声明：setFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; 差异内容：setFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; | api/@hms.pcService.fileGuard.d.ts |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：FileGuard； API声明：setFileCustomTag(path: string, tagList: Array<string>): Promise<void>; 差异内容：setFileCustomTag(path: string, tagList: Array<string>): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：FileGuard； API声明：unsetFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; 差异内容：unsetFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void; | api/@hms.pcService.fileGuard.d.ts |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：FileGuard； API声明：unsetFileCustomTag(path: string, tagList: Array<string>): Promise<void>; 差异内容：unsetFileCustomTag(path: string, tagList: Array<string>): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
