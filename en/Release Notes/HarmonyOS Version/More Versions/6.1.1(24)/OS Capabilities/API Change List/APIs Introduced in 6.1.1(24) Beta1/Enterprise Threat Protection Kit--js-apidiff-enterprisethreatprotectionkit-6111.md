---
title: "Enterprise Threat Protection Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisethreatprotectionkit-6111
fileName: js-apidiff-enterprisethreatprotectionkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Enterprise Threat Protection Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace virusRemediation Difference: declare namespace virusRemediation | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: export enum ScanTargetType Difference: export enum ScanTargetType | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: ScanTargetType; API declaration: BUNDLE = 0 Difference: BUNDLE = 0 | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: ScanTargetType; API declaration: SANDBOX = 1 Difference: SANDBOX = 1 | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: export interface IsolatedFileInfo Difference: export interface IsolatedFileInfo | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: IsolatedFileInfo; API declaration: id: string; Difference: id: string; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: IsolatedFileInfo; API declaration: absolutePath: string; Difference: absolutePath: string; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: IsolatedFileInfo; API declaration: size: number; Difference: size: number; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: IsolatedFileInfo; API declaration: isolatedTime: number; Difference: isolatedTime: number; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: export interface ScanCallback Difference: export interface ScanCallback | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: ScanCallback; API declaration: onReceive(paths: string[]): void; Difference: onReceive(paths: string[]): void; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: ScanCallback; API declaration: onComplete(): void; Difference: onComplete(): void; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: ScanCallback; API declaration: onError(code: number, message: string): void; Difference: onError(code: number, message: string): void; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: export interface QueryCallback Difference: export interface QueryCallback | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: QueryCallback; API declaration: onQuery(files: IsolatedFileInfo[]): void; Difference: onQuery(files: IsolatedFileInfo[]): void; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: QueryCallback; API declaration: onComplete(): void; Difference: onComplete(): void; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: QueryCallback; API declaration: onError(code: number, message: string): void; Difference: onError(code: number, message: string): void; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: function isolateThreatFile(path: string): Promise<string>; Difference: function isolateThreatFile(path: string): Promise<string>; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: function restoreIsolatedFile(id: string): Promise<string>; Difference: function restoreIsolatedFile(id: string): Promise<string>; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: function removeIsolatedFile(id: string): Promise<void>; Difference: function removeIsolatedFile(id: string): Promise<void>; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: function queryIsolatedFiles(callback: QueryCallback, batchNum?: number): void; Difference: function queryIsolatedFiles(callback: QueryCallback, batchNum?: number): void; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: function openFile(path: string): Promise<number>; Difference: function openFile(path: string): Promise<number>; | api/@hms.pcService.virusRemediation.d.ts |
| API added | NA | Class Name: virusRemediation; API declaration: function scanBundleFiles(type: ScanTargetType, callback: ScanCallback, bundleName?: string, batchNum?: number): void; Difference: function scanBundleFiles(type: ScanTargetType, callback: ScanCallback, bundleName?: string, batchNum?: number): void; | api/@hms.pcService.virusRemediation.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.pcService.virusRemediation.d.ts Difference: EnterpriseThreatProtectionKit | api/@hms.pcService.virusRemediation.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: kits@kit.EnterpriseThreatProtectionKit.d.ts Difference: EnterpriseThreatProtectionKit | kits/@kit.EnterpriseThreatProtectionKit.d.ts |
