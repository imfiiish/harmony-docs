---
title: "Enterprise DataGuard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisedataguardkit-6111
fileName: js-apidiff-enterprisedataguardkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Enterprise DataGuard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: fileGuard; API declaration: enum AuthenticateKeyType Difference: enum AuthenticateKeyType | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: AuthenticateKeyType; API declaration: PUBLIC_KEY = 0 Difference: PUBLIC_KEY = 0 | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: AuthenticateKeyType; API declaration: PRIVATE_KEY = 1 Difference: PRIVATE_KEY = 1 | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: fileGuard; API declaration: enum AuthenticateDeviceType Difference: enum AuthenticateDeviceType | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: AuthenticateDeviceType; API declaration: UPPER = 0 Difference: UPPER = 0 | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: AuthenticateDeviceType; API declaration: LOWER = 1 Difference: LOWER = 1 | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: FileGuard; API declaration: addUnrestrictedApplicationList(appIds: Array<string>, userId?: number): Promise<void>; Difference: addUnrestrictedApplicationList(appIds: Array<string>, userId?: number): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: FileGuard; API declaration: removeUnrestrictedApplicationList(appIds: Array<string>, userId?: number): Promise<void>; Difference: removeUnrestrictedApplicationList(appIds: Array<string>, userId?: number): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: FileGuard; API declaration: getUnrestrictedApplicationList(userId?: number): Promise<Array<string>>; Difference: getUnrestrictedApplicationList(userId?: number): Promise<Array<string>>; | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: FileGuard; API declaration: setHdcAuthenticationKey(devType: AuthenticateDeviceType, keyType: AuthenticateKeyType, key: Uint8Array): Promise<void>; Difference: setHdcAuthenticationKey(devType: AuthenticateDeviceType, keyType: AuthenticateKeyType, key: Uint8Array): Promise<void>; | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: FileGuard; API declaration: onPrintStartup(callback: Callback<void>): void; Difference: onPrintStartup(callback: Callback<void>): void; | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: FileGuard; API declaration: offPrintStartup(callback?: Callback<void>): void; Difference: offPrintStartup(callback?: Callback<void>): void; | api/@hms.pcService.fileGuard.d.ts |
| API added | NA | Class Name: recoveryKey; API declaration: function verifyUserByDialog(userId: number): Promise<void>; Difference: function verifyUserByDialog(userId: number): Promise<void>; | api/@hms.pcService.recoveryKeyService.d.ts |
