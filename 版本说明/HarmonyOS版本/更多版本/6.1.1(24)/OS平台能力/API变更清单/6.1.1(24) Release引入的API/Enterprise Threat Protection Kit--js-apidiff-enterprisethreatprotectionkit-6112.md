---
title: "Enterprise Threat Protection Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-enterprisethreatprotectionkit-6112
fileName: js-apidiff-enterprisethreatprotectionkit-6112
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.1(24) > OS平台能力 > API变更清单 > 6.1.1(24) Release引入的API"
updated: "2026-11-30 09:44:19"
---
# Enterprise Threat Protection Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：virusRemediation； API声明：function isolateThreatFile(path: string): Promise<string>; 差异内容：NA | 类名：virusRemediation； API声明：function isolateThreatFile(path: string): Promise<string>; 差异内容：1023801001 | api/@hms.pcService.virusRemediation.d.ts |
| 新增错误码 | 类名：virusRemediation； API声明：function restoreIsolatedFile(id: string): Promise<string>; 差异内容：NA | 类名：virusRemediation； API声明：function restoreIsolatedFile(id: string): Promise<string>; 差异内容：1023801001,1023802003,1023803001 | api/@hms.pcService.virusRemediation.d.ts |
| 新增错误码 | 类名：virusRemediation； API声明：function removeIsolatedFile(id: string): Promise<void>; 差异内容：NA | 类名：virusRemediation； API声明：function removeIsolatedFile(id: string): Promise<void>; 差异内容：1023801001,1023803001 | api/@hms.pcService.virusRemediation.d.ts |
| 新增错误码 | 类名：virusRemediation； API声明：function queryIsolatedFiles(callback: QueryCallback, batchNum?: number): void; 差异内容：NA | 类名：virusRemediation； API声明：function queryIsolatedFiles(callback: QueryCallback, batchNum?: number): void; 差异内容：1023801001 | api/@hms.pcService.virusRemediation.d.ts |
| 新增错误码 | 类名：virusRemediation； API声明：function openFile(path: string): Promise<number>; 差异内容：NA | 类名：virusRemediation； API声明：function openFile(path: string): Promise<number>; 差异内容：1023801001,1023803001,1023804001 | api/@hms.pcService.virusRemediation.d.ts |
| 新增错误码 | 类名：virusRemediation； API声明：function scanBundleFiles(type: ScanTargetType, callback: ScanCallback, bundleName?: string, batchNum?: number): void; 差异内容：NA | 类名：virusRemediation； API声明：function scanBundleFiles(type: ScanTargetType, callback: ScanCallback, bundleName?: string, batchNum?: number): void; 差异内容：1023801001 | api/@hms.pcService.virusRemediation.d.ts |
