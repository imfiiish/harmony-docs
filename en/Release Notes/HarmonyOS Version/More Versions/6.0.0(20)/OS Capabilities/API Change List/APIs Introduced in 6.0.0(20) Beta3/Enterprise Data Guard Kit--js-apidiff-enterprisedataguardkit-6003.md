---
title: "Enterprise Data Guard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisedataguardkit-6003
fileName: js-apidiff-enterprisedataguardkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Enterprise Data Guard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: recoveryKey; API declaration: function verifyUserIdentityEnterprise(userId: number, userType: number, pinCode: string): Promise<void>; Difference: function verifyUserIdentityEnterprise(userId: number, userType: number, pinCode: string): Promise<void>; | api/@hms.pcService.recoveryKeyService.d.ts |
| API added | NA | Class Name: recoveryKey; API declaration: function getEnterpriseRecoveryKeyForResettingPin(userId: number, userType: number): Promise<EnterpriseRecoveryKeyInfo>; Difference: function getEnterpriseRecoveryKeyForResettingPin(userId: number, userType: number): Promise<EnterpriseRecoveryKeyInfo>; | api/@hms.pcService.recoveryKeyService.d.ts |
