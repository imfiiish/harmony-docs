---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-6101
fileName: js-apidiff-devicesecuritykit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: trustedAppService; API declaration: function createAttestKey(options: AttestOptions): Promise<void>; Difference: NA | Class Name: trustedAppService; API declaration: function createAttestKey(options: AttestOptions): Promise<void>; Difference: 201 | api/@hms.security.trustedAppService.d.ts |
| Error code added | Class Name: trustedAppService; API declaration: function destroyAttestKey(): Promise<void>; Difference: NA | Class Name: trustedAppService; API declaration: function destroyAttestKey(): Promise<void>; Difference: 201 | api/@hms.security.trustedAppService.d.ts |
| Error code added | Class Name: trustedAppService; API declaration: function initializeAttestContext(userData: string, options: AttestOptions): Promise<AttestReturnResult>; Difference: NA | Class Name: trustedAppService; API declaration: function initializeAttestContext(userData: string, options: AttestOptions): Promise<AttestReturnResult>; Difference: 201 | api/@hms.security.trustedAppService.d.ts |
| Error code added | Class Name: trustedAppService; API declaration: function finalizeAttestContext(options: AttestOptions): Promise<void>; Difference: NA | Class Name: trustedAppService; API declaration: function finalizeAttestContext(options: AttestOptions): Promise<void>; Difference: 201 | api/@hms.security.trustedAppService.d.ts |
| Error code added | Class Name: trustedAppService; API declaration: function procSecImageTransform(srcSecImage: ArrayBuffer, procParams: SecImageProcParamsArray): Promise<SecImageBuffer>; Difference: NA | Class Name: trustedAppService; API declaration: function procSecImageTransform(srcSecImage: ArrayBuffer, procParams: SecImageProcParamsArray): Promise<SecImageBuffer>; Difference: 1011500011,201 | api/@hms.security.trustedAppService.d.ts |
| Error code deleted | Class Name: securityAudit; API declaration: function on(type: 'auditEventOccur', auditEventInfo: AuditEventInfo, callback: Callback<AuditEvent>): void; Difference: 401 | Class Name: securityAudit; API declaration: function on(type: 'auditEventOccur', auditEventInfo: AuditEventInfo, callback: Callback<AuditEvent>): void; Difference: NA | api/@hms.security.securityAudit.d.ts |
| Error code deleted | Class Name: securityAudit; API declaration: function off(type: 'auditEventOccur', auditEventInfo: AuditEventInfo, callback?: Callback<AuditEvent>): void; Difference: 401 | Class Name: securityAudit; API declaration: function off(type: 'auditEventOccur', auditEventInfo: AuditEventInfo, callback?: Callback<AuditEvent>): void; Difference: NA | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: SMB_FILE_SEND = 0x0F000001 Difference: SMB_FILE_SEND = 0x0F000001 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: KIA_PRE_OPEN = 0x1C000014 Difference: KIA_PRE_OPEN = 0x1C000014 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: HDC_DEBUG = 0x27000100 Difference: HDC_DEBUG = 0x27000100 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: HDC_DEBUG_INTERCEPTED = 0x27000101 Difference: HDC_DEBUG_INTERCEPTED = 0x27000101 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: USER_SPACE_DATA_TRANSFER = 0x2F000000 Difference: USER_SPACE_DATA_TRANSFER = 0x2F000000 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: USER_SPACE_DATA_TRANSFER_POLICY = 0x2F000001 Difference: USER_SPACE_DATA_TRANSFER_POLICY = 0x2F000001 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: SERIAL_PORT_ACCESS = 0x30000100 Difference: SERIAL_PORT_ACCESS = 0x30000100 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: NETWORK_INTERCEPTED = 0x03000002 Difference: NETWORK_INTERCEPTED = 0x03000002 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: WIFI_INTERCEPTED = 0x03000100 Difference: WIFI_INTERCEPTED = 0x03000100 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: NotifyEvent; API declaration: PRINT_INTERCEPTED = 0x2E000001 Difference: PRINT_INTERCEPTED = 0x2E000001 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: enum AntiPeepOptionsResult Difference: enum AntiPeepOptionsResult | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: AntiPeepOptionsResult; API declaration: SUCCESS = 0 Difference: SUCCESS = 0 | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: AntiPeepOptionsResult; API declaration: FAIL = 1 Difference: FAIL = 1 | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: AntiPeepOptionsResult; API declaration: ALREADY_ON = 2 Difference: ALREADY_ON = 2 | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: function requestAntiPeepOptions(context: Context): Promise<AntiPeepOptionsResult>; Difference: function requestAntiPeepOptions(context: Context): Promise<AntiPeepOptionsResult>; | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: function publishAntiPeepInformation(): Promise<void>; Difference: function publishAntiPeepInformation(): Promise<void>; | api/@hms.security.dlpAntiPeep.d.ts |
