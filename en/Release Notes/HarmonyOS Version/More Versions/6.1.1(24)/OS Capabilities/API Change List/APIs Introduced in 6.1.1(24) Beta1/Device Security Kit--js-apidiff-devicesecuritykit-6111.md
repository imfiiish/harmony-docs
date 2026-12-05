---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-6111
fileName: js-apidiff-devicesecuritykit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:11"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: trustedAuthentication; API declaration: function enableTrustedAuthentication(challenge: Uint8Array, pwdInfo: PasswordInfo, label: TUILable): Promise<AuthInfo>; Difference: NA | Class Name: trustedAuthentication; API declaration: function enableTrustedAuthentication(challenge: Uint8Array, pwdInfo: PasswordInfo, label: TUILable): Promise<AuthInfo>; Difference: 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name: trustedAuthentication; API declaration: function modifyTrustedAuthenticationPwd(challenge: Uint8Array, pwdInfo: PasswordInfo, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: NA | Class Name: trustedAuthentication; API declaration: function modifyTrustedAuthenticationPwd(challenge: Uint8Array, pwdInfo: PasswordInfo, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name: trustedAuthentication; API declaration: function disableTrustedAuthentication(challenge: Uint8Array, needAuth: boolean, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: NA | Class Name: trustedAuthentication; API declaration: function disableTrustedAuthentication(challenge: Uint8Array, needAuth: boolean, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name: trustedAuthentication; API declaration: function trustedAuthentication(challenge: Uint8Array, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: NA | Class Name: trustedAuthentication; API declaration: function trustedAuthentication(challenge: Uint8Array, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name: trustedAuthentication; API declaration: function procContentAuthentication(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken>; Difference: NA | Class Name: trustedAuthentication; API declaration: function procContentAuthentication(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken>; Difference: 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name: trustedAuthentication; API declaration: function exportData(authID: bigint, label: TUILable): Promise<ArrayBuffer>; Difference: NA | Class Name: trustedAuthentication; API declaration: function exportData(authID: bigint, label: TUILable): Promise<ArrayBuffer>; Difference: 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name: trustedAuthentication; API declaration: function checkConfirmUITextFormat(text: string): Promise<TextCheckResult>; Difference: NA | Class Name: trustedAuthentication; API declaration: function checkConfirmUITextFormat(text: string): Promise<TextCheckResult>; Difference: 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_TUI_OCCUPIED = 1019100025 Difference: TRUSTED_AUTH_ERROR_TUI_OCCUPIED = 1019100025 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: CS_VERIFY_NULL = 0x12001081 Difference: CS_VERIFY_NULL = 0x12001081 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: CS_VERIFY_ABNORMAL = 0x12001082 Difference: CS_VERIFY_ABNORMAL = 0x12001082 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: FS_MOUNT_ABNORMAL = 0x1C001102 Difference: FS_MOUNT_ABNORMAL = 0x1C001102 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: DRIVER_CS_ABNORMAL = 0x1C001200 Difference: DRIVER_CS_ABNORMAL = 0x1C001200 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: DRIVER_MMAP_ABNORMAL = 0x1C001201 Difference: DRIVER_MMAP_ABNORMAL = 0x1C001201 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: KERNEL_MEMORY_ABNORMAL = 0x1C001300 Difference: KERNEL_MEMORY_ABNORMAL = 0x1C001300 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: PROCESS_DEBUG_ABNORMAL = 0x1C001401 Difference: PROCESS_DEBUG_ABNORMAL = 0x1C001401 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: PROCESS_CRASH_ABNORMAL = 0x1C001402 Difference: PROCESS_CRASH_ABNORMAL = 0x1C001402 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: PROCESS_PRIVILEGE_ESCALATION = 0x1C001403 Difference: PROCESS_PRIVILEGE_ESCALATION = 0x1C001403 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: function acquireCodeSign(path: string): string; Difference: function acquireCodeSign(path: string): string; | api/@hms.security.securityAudit.d.ts |
| API updated to support for atomic services | Class Name: global; API declaration: declare namespace businessRiskIntelligentDetection Difference: NA | Class Name: global; API declaration: declare namespace businessRiskIntelligentDetection Difference: atomicservice | api/@hms.security.businessRiskIntelligentDetection.d.ts |
