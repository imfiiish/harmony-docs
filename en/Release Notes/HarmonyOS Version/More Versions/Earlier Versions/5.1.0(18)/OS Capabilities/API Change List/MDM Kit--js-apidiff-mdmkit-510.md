---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-510
fileName: js-apidiff-mdmkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: securityManager; API declaration: function installUserCertificate(admin: Want, certificate: CertBlob, accountId: number): string; Difference: function installUserCertificate(admin: Want, certificate: CertBlob, accountId: number): string; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function setAppClipboardPolicy(admin: Want, bundleName: string, accountId: number, policy: ClipboardPolicy): void; Difference: function setAppClipboardPolicy(admin: Want, bundleName: string, accountId: number, policy: ClipboardPolicy): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function getAppClipboardPolicy(admin: Want, bundleName: string, accountId: number): string; Difference: function getAppClipboardPolicy(admin: Want, bundleName: string, accountId: number): string; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function getUserCertificates(admin: Want, accountId: number): Array<string>; Difference: function getUserCertificates(admin: Want, accountId: number): Array<string>; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: ManagedEvent; API declaration: MANAGED_EVENT_ACCOUNT_ADDED = 5 Difference: MANAGED_EVENT_ACCOUNT_ADDED = 5 | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name: ManagedEvent; API declaration: MANAGED_EVENT_ACCOUNT_SWITCHED = 6 Difference: MANAGED_EVENT_ACCOUNT_SWITCHED = 6 | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name: ManagedEvent; API declaration: MANAGED_EVENT_ACCOUNT_REMOVED = 7 Difference: MANAGED_EVENT_ACCOUNT_REMOVED = 7 | api/@ohos.enterprise.adminManager.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onAccountAdded(accountId: number): void; Difference: onAccountAdded(accountId: number): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onAccountSwitched(accountId: number): void; Difference: onAccountSwitched(accountId: number): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onAccountRemoved(accountId: number): void; Difference: onAccountRemoved(accountId: number): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
