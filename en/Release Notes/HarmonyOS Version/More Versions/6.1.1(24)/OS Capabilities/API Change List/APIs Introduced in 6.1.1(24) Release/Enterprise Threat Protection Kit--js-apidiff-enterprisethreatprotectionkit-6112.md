---
title: "Enterprise Threat Protection Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisethreatprotectionkit-6112
fileName: js-apidiff-enterprisethreatprotectionkit-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:11"
---
# Enterprise Threat Protection Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: virusRemediation; API declaration: function isolateThreatFile(path: string): Promise<string>; Difference: NA | Class Name: virusRemediation; API declaration: function isolateThreatFile(path: string): Promise<string>; Difference: 1023801001 | api/@hms.pcService.virusRemediation.d.ts |
| Error code added | Class Name: virusRemediation; API declaration: function restoreIsolatedFile(id: string): Promise<string>; Difference: NA | Class Name: virusRemediation; API declaration: function restoreIsolatedFile(id: string): Promise<string>; Difference: 1023801001,1023802003,1023803001 | api/@hms.pcService.virusRemediation.d.ts |
| Error code added | Class Name: virusRemediation; API declaration: function removeIsolatedFile(id: string): Promise<void>; Difference: NA | Class Name: virusRemediation; API declaration: function removeIsolatedFile(id: string): Promise<void>; Difference: 1023801001,1023803001 | api/@hms.pcService.virusRemediation.d.ts |
| Error code added | Class Name: virusRemediation; API declaration: function queryIsolatedFiles(callback: QueryCallback, batchNum?: number): void; Difference: NA | Class Name: virusRemediation; API declaration: function queryIsolatedFiles(callback: QueryCallback, batchNum?: number): void; Difference: 1023801001 | api/@hms.pcService.virusRemediation.d.ts |
| Error code added | Class Name: virusRemediation; API declaration: function openFile(path: string): Promise<number>; Difference: NA | Class Name: virusRemediation; API declaration: function openFile(path: string): Promise<number>; Difference: 1023801001,1023803001,1023804001 | api/@hms.pcService.virusRemediation.d.ts |
| Error code added | Class Name: virusRemediation; API declaration: function scanBundleFiles(type: ScanTargetType, callback: ScanCallback, bundleName?: string, batchNum?: number): void; Difference: NA | Class Name: virusRemediation; API declaration: function scanBundleFiles(type: ScanTargetType, callback: ScanCallback, bundleName?: string, batchNum?: number): void; Difference: 1023801001 | api/@hms.pcService.virusRemediation.d.ts |
