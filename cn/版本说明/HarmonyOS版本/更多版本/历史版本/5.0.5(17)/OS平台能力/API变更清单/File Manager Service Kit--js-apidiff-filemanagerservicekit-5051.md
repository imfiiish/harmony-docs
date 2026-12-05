---
title: "File Manager Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-filemanagerservicekit-5051
fileName: js-apidiff-filemanagerservicekit-5051
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.5(17) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:17"
---
# File Manager Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：declare namespace fileManagerService 差异内容：declare namespace fileManagerService | api/@hms.filemanagement.fileManagerService.d.ts |
| 新增API | NA | 类名：fileManagerService； API声明：function deleteToTrash(uri: string): Promise<string>; 差异内容：function deleteToTrash(uri: string): Promise<string>; | api/@hms.filemanagement.fileManagerService.d.ts |
| 新增API | NA | 类名：fileManagerService； API声明：function getFileIconSync(fileType: string): string \| Resource; 差异内容：function getFileIconSync(fileType: string): string \| Resource; | api/@hms.filemanagement.fileManagerService.d.ts |
| 新增API | NA | 类名：fileManagerService； API声明：function getFileIcon(fileType: string): Promise<string \| Resource>; 差异内容：function getFileIcon(fileType: string): Promise<string \| Resource>; | api/@hms.filemanagement.fileManagerService.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@hms.filemanagement.fileManagerService.d.ts 差异内容：FileManagerServiceKit | api/@hms.filemanagement.fileManagerService.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：kits@kit.FileManagerServiceKit.d.ts 差异内容：FileManagerServiceKit | kits/@kit.FileManagerServiceKit.d.ts |
