---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-6003
fileName: js-apidiff-devicesecuritykit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: trustedAuthentication; API declaration: function procContentAuthentication(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken>; Difference: NA | Class Name: trustedAuthentication; API declaration: function procContentAuthentication(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken>; Difference: 1019100021 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name: trustedAuthentication; API declaration: function getBiometricAuthToken(operType: OperateType, tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken>; Difference: NA | Class Name: trustedAuthentication; API declaration: function getBiometricAuthToken(operType: OperateType, tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken>; Difference: 1019100005,1019100019,1019100020 | api/@hms.security.trustedAuthentication.d.ts |
| Error code deleted | Class Name: trustedAuthentication; API declaration: function getBiometricAuthToken(operType: OperateType, tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken>; Difference: 1019100007 | Class Name: trustedAuthentication; API declaration: function getBiometricAuthToken(operType: OperateType, tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken>; Difference: NA | api/@hms.security.trustedAuthentication.d.ts |
| Enumerated value assignment changed | Class Name: NotifyEvent; API declaration: FILE_INTERCEPTED = 0x2700003C Difference: 0x2700003C | Class Name: NotifyEvent; API declaration: FILE_INTERCEPTED = 0x1C001100 Difference: 0x1C001100 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: enum AuthEvent Difference: enum AuthEvent | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthEvent; API declaration: FILE_CREATE = 0x1C801100 Difference: FILE_CREATE = 0x1C801100 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthEvent; API declaration: FILE_OPEN = 0x1C801101 Difference: FILE_OPEN = 0x1C801101 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthEvent; API declaration: FILE_RENAME = 0x1C801102 Difference: FILE_RENAME = 0x1C801102 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthEvent; API declaration: FILE_DELETE = 0x1C801103 Difference: FILE_DELETE = 0x1C801103 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthEvent; API declaration: FILE_SETEXTATTR = 0x1C801104 Difference: FILE_SETEXTATTR = 0x1C801104 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthEvent; API declaration: FILE_DELETEEXTATTR = 0x1C801105 Difference: FILE_DELETEEXTATTR = 0x1C801105 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: enum AuthResult Difference: enum AuthResult | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthResult; API declaration: ALLOW = 0 Difference: ALLOW = 0 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthResult; API declaration: DENY = 1 Difference: DENY = 1 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: interface AuthClient Difference: interface AuthClient | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthClient; API declaration: subscribe(events: AuthEvent[]): void; Difference: subscribe(events: AuthEvent[]): void; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthClient; API declaration: unsubscribe(events: AuthEvent[]): void; Difference: unsubscribe(events: AuthEvent[]): void; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthClient; API declaration: addFilter(event: AuthEvent, filter: Filter): void; Difference: addFilter(event: AuthEvent, filter: Filter): void; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthClient; API declaration: removeFilter(event: AuthEvent, filter: Filter): void; Difference: removeFilter(event: AuthEvent, filter: Filter): void; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: AuthClient; API declaration: auth(auditEvent: AuditEvent, authResult: AuthResult): void; Difference: auth(auditEvent: AuditEvent, authResult: AuthResult): void; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: function newAuthClient(callback: Callback<AuditEvent>): AuthClient; Difference: function newAuthClient(callback: Callback<AuditEvent>): AuthClient; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: function deleteAuthClient(client: AuthClient): void; Difference: function deleteAuthClient(client: AuthClient): void; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: function queryAllProcesses(): string; Difference: function queryAllProcesses(): string; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: securityAudit; API declaration: function queryProcesses(pids: number[]): string; Difference: function queryProcesses(pids: number[]): string; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_GET_REMAIN_TIME = 1019100017 Difference: TRUSTED_AUTH_ERROR_GET_REMAIN_TIME = 1019100017 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_DISABLE_BIO_AUTH = 1019100018 Difference: TRUSTED_AUTH_ERROR_DISABLE_BIO_AUTH = 1019100018 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_BIO_MISMATCH = 1019100019 Difference: TRUSTED_AUTH_ERROR_BIO_MISMATCH = 1019100019 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_BIO_REPEATED_BIND = 1019100020 Difference: TRUSTED_AUTH_ERROR_BIO_REPEATED_BIND = 1019100020 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_NOT_BIND_BIO = 1019100021 Difference: TRUSTED_AUTH_ERROR_NOT_BIND_BIO = 1019100021 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function getRemainAuthTimes(authID: bigint): Promise<number>; Difference: function getRemainAuthTimes(authID: bigint): Promise<number>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function disableTrustedBioAuthentication(authID: bigint, authType: AuthType): Promise<void>; Difference: function disableTrustedBioAuthentication(authID: bigint, authType: AuthType): Promise<void>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: businessRiskIntelligentDetection; API declaration: interface SimulatedClickDetectionRequest Difference: interface SimulatedClickDetectionRequest | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| API added | NA | Class Name: SimulatedClickDetectionRequest; API declaration: version?: number; Difference: version?: number; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| API added | NA | Class Name: businessRiskIntelligentDetection; API declaration: function detectSimulatedClickRisk(params: SimulatedClickDetectionRequest): Promise<string>; Difference: function detectSimulatedClickRisk(params: SimulatedClickDetectionRequest): Promise<string>; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
