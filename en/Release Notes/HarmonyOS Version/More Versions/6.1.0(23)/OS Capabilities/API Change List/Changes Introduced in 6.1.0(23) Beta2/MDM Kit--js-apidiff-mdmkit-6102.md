---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-6102
fileName: js-apidiff-mdmkit-6102
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta2"
updated: "2026-09-14 03:12:10"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name: restrictions; API declaration: function setDisallowedPolicy(admin: Want, feature: string, disallow: boolean): void; Difference: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS | Class Name: restrictions; API declaration: function setDisallowedPolicy(admin: Want, feature: string, disallow: boolean): void; Difference: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS or ohos.permission.ENTERPRISE_MANAGE_NETWORK | api/@ohos.enterprise.restrictions.d.ts |
| Permission changed | Class Name: restrictions; API declaration: function getDisallowedPolicy(admin: Want \| null, feature: string): boolean; Difference: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS | Class Name: restrictions; API declaration: function getDisallowedPolicy(admin: Want \| null, feature: string): boolean; Difference: ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS or ohos.permission.ENTERPRISE_MANAGE_NETWORK | api/@ohos.enterprise.restrictions.d.ts |
| API deleted | Class Name: securityManager; API declaration: function installEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, fd: number, accountId: number): void; Difference: function installEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, fd: number, accountId: number): void; | NA | api/@ohos.enterprise.securityManager.d.ts |
| API deleted | Class Name: securityManager; API declaration: function uninstallEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, accountId: number): void; Difference: function uninstallEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, accountId: number): void; | NA | api/@ohos.enterprise.securityManager.d.ts |
