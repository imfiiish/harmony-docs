---
title: "Enterprise DataGuard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-enterprisedataguardkit-5032
fileName: js-apidiff-enterprisedataguardkit-5032
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.3(15) > OS平台能力 > API变更清单 > HarmonyOS 5.0.3(15) Beta2引入的API"
updated: "2026-11-30 09:44:37"
---
# Enterprise DataGuard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明： declare namespace recoveryKey 差异内容： declare namespace recoveryKey | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明： export interface EnterpriseRecoveryKeyInfo 差异内容： export interface EnterpriseRecoveryKeyInfo | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：EnterpriseRecoveryKeyInfo； API声明：enterpriseRecoveryKey: Uint8Array; 差异内容：enterpriseRecoveryKey: Uint8Array; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：EnterpriseRecoveryKeyInfo； API声明：exportPublicKey: Uint8Array; 差异内容：exportPublicKey: Uint8Array; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：EnterpriseRecoveryKeyInfo； API声明：iv: Uint8Array; 差异内容：iv: Uint8Array; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：EnterpriseRecoveryKeyInfo； API声明：tag: Uint8Array; 差异内容：tag: Uint8Array; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：function getAuthChallenge(): Promise<Uint8Array>; 差异内容：function getAuthChallenge(): Promise<Uint8Array>; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：function updateEnterpriseCertificate(signature: Uint8Array, cert: Uint8Array): Promise<number>; 差异内容：function updateEnterpriseCertificate(signature: Uint8Array, cert: Uint8Array): Promise<number>; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：function getEnterpriseRecoveryKey(userId: number): Promise<EnterpriseRecoveryKeyInfo>; 差异内容：function getEnterpriseRecoveryKey(userId: number): Promise<EnterpriseRecoveryKeyInfo>; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：function deleteEnterpriseRecoveryKey(userId: number, signature: Uint8Array): Promise<number>; 差异内容：function deleteEnterpriseRecoveryKey(userId: number, signature: Uint8Array): Promise<number>; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：on(type: 'kiaCopy', callback: Callback<string>): void; 差异内容：on(type: 'kiaCopy', callback: Callback<string>): void; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：off(type: 'kiaCopy', callback?: Callback<string>): void; 差异内容：off(type: 'kiaCopy', callback?: Callback<string>): void; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：on(type: 'kiaRename', callback: Callback<string>): void; 差异内容：on(type: 'kiaRename', callback: Callback<string>): void; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：off(type: 'kiaRename', callback?: Callback<string>): void; 差异内容：off(type: 'kiaRename', callback?: Callback<string>): void; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：on(type: 'kiaCompress', callback: Callback<string>): void; 差异内容：on(type: 'kiaCompress', callback: Callback<string>): void; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：off(type: 'kiaCompress', callback?: Callback<string>): void; 差异内容：off(type: 'kiaCompress', callback?: Callback<string>): void; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：setKiaWatermarkImage(image: Uint8Array, info: string): Promise<void>; 差异内容：setKiaWatermarkImage(image: Uint8Array, info: string): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| kit变更 | NA | EnterpriseDataGuardKit | api/@hms.pcService.recoveryKeyService.d.ts |
