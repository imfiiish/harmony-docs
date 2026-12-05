---
title: "Enterprise Data Guard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-enterprisedataguardkit-26011
fileName: js-apidiff-enterprisedataguardkit-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# Enterprise Data Guard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 权限变更 | 类名：FileGuard； API声明：openFileWrite(path: string): Promise<number>; 差异内容：ohos.permission.FILE_GUARD_MANAGER | 类名：FileGuard； API声明：openFileWrite(path: string): Promise<number>; 差异内容：ohos.permission.FILE_GUARD_MANAGER or ohos.permission.FILE_GUARD_FILE_WRITE [since 26.0.1] | api/@hms.pcService.fileGuard.d.ts |
| 权限变更 | 类名：FileGuard； API声明：openFileWrite(path: string, callback: AsyncCallback<number>): void; 差异内容：ohos.permission.FILE_GUARD_MANAGER | 类名：FileGuard； API声明：openFileWrite(path: string, callback: AsyncCallback<number>): void; 差异内容：ohos.permission.FILE_GUARD_MANAGER or ohos.permission.FILE_GUARD_FILE_WRITE [since 26.0.1] | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：fileGuard； API声明：export enum DeletePolicyType 差异内容：export enum DeletePolicyType | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：ALL_POLICY = 0 差异内容：ALL_POLICY = 0 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：NETWORK_POLICY = 1 差异内容：NETWORK_POLICY = 1 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：KIA_LIST = 2 差异内容：KIA_LIST = 2 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：BLUETOOTH_POLICY = 3 差异内容：BLUETOOTH_POLICY = 3 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：NEARLINK_POLICY = 4 差异内容：NEARLINK_POLICY = 4 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：TRUST_APP_LIST_POLICY = 5 差异内容：TRUST_APP_LIST_POLICY = 5 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：TAG_1 = 10 差异内容：TAG_1 = 10 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：TAG_2 = 11 差异内容：TAG_2 = 11 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：TAG_3 = 12 差异内容：TAG_3 = 12 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：TAG_4 = 13 差异内容：TAG_4 = 13 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：DeletePolicyType； API声明：TAG_5 = 14 差异内容：TAG_5 = 14 | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：queryTrustedProcessUid(): Promise<Array<number>>; 差异内容：queryTrustedProcessUid(): Promise<Array<number>>; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：addTrustedProcessUid(uids: Array<number>): Promise<void>; 差异内容：addTrustedProcessUid(uids: Array<number>): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：removeTrustedProcessUid(uids: Array<number>): Promise<void>; 差异内容：removeTrustedProcessUid(uids: Array<number>): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：deletePolicy(type: DeletePolicyType, userId?: number): Promise<void>; 差异内容：deletePolicy(type: DeletePolicyType, userId?: number): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：FileGuard； API声明：setKiaFileProtectionMode(protectionEnabled: boolean): Promise<void>; 差异内容：setKiaFileProtectionMode(protectionEnabled: boolean): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：export interface DataVolumeEnterpriseRecoveryKeyInfo 差异内容：export interface DataVolumeEnterpriseRecoveryKeyInfo | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：DataVolumeEnterpriseRecoveryKeyInfo； API声明：keyInfo: EnterpriseRecoveryKeyInfo; 差异内容：keyInfo: EnterpriseRecoveryKeyInfo; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：DataVolumeEnterpriseRecoveryKeyInfo； API声明：uuid: string; 差异内容：uuid: string; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：function getDataVolumeEnterpriseRecoveryKey(path?: string): Promise<Array<DataVolumeEnterpriseRecoveryKeyInfo>>; 差异内容：function getDataVolumeEnterpriseRecoveryKey(path?: string): Promise<Array<DataVolumeEnterpriseRecoveryKeyInfo>>; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：function verifyUserByEnterpriseAuthentication(userId: number, inputData: string): Promise<void>; 差异内容：function verifyUserByEnterpriseAuthentication(userId: number, inputData: string): Promise<void>; | api/@hms.pcService.recoveryKeyService.d.ts |
