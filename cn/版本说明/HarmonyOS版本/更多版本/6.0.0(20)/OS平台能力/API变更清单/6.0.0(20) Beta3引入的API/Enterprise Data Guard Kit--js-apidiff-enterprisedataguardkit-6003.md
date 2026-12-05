---
title: "Enterprise Data Guard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-enterprisedataguardkit-6003
fileName: js-apidiff-enterprisedataguardkit-6003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta3引入的API"
updated: "2026-11-30 09:44:20"
---
# Enterprise Data Guard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：recoveryKey； API声明：function verifyUserIdentityEnterprise(userId: number, userType: number, pinCode: string): Promise<void>; 差异内容：function verifyUserIdentityEnterprise(userId: number, userType: number, pinCode: string): Promise<void>; | api/@hms.pcService.recoveryKeyService.d.ts |
| 新增API | NA | 类名：recoveryKey； API声明：function getEnterpriseRecoveryKeyForResettingPin(userId: number, userType: number): Promise<EnterpriseRecoveryKeyInfo>; 差异内容：function getEnterpriseRecoveryKeyForResettingPin(userId: number, userType: number): Promise<EnterpriseRecoveryKeyInfo>; | api/@hms.pcService.recoveryKeyService.d.ts |
