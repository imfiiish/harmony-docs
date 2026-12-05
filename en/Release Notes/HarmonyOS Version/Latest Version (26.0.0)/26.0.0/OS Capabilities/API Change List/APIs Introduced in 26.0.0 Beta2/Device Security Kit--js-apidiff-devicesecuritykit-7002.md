---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-7002
fileName: js-apidiff-devicesecuritykit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：trustedAuthentication； API declaration：function enableTrustedAuthentication(challenge: Uint8Array, pwdInfo: PasswordInfo, label: TUILable): Promise<AuthInfo>; Difference：NA | Class Name：trustedAuthentication； API declaration：function enableTrustedAuthentication(challenge: Uint8Array, pwdInfo: PasswordInfo, label: TUILable): Promise<AuthInfo>; Difference：801 | api/@hms.security.trustedAuthentication.d.ts |
| Error code added | Class Name：trustedAuthentication； API declaration：function getSecurityLevel(authID?: bigint): Promise<SecurityLevel>; Difference：NA | Class Name：trustedAuthentication； API declaration：function getSecurityLevel(authID?: bigint): Promise<SecurityLevel>; Difference：1019100012 | api/@hms.security.trustedAuthentication.d.ts |
| Error code deleted | Class Name：riskControlEngine； API declaration：function importRiskFactors(data: ImportData): Promise<void>; Difference：1010800001 | Class Name：riskControlEngine； API declaration：function importRiskFactors(data: ImportData): Promise<void>; Difference：NA | api/@hms.security.riskControlEngine.d.ts |
| Error code deleted | Class Name：riskControlEngine； API declaration：function getRiskControlResult(req: RiskControlDetectionRequest): Promise<RiskControlDetectionResponse>; Difference：1010800001 | Class Name：riskControlEngine； API declaration：function getRiskControlResult(req: RiskControlDetectionRequest): Promise<RiskControlDetectionResponse>; Difference：NA | api/@hms.security.riskControlEngine.d.ts |
| Error code changed兼容 | Class Name：safetyDetect； API declaration：function queryRiskFactors(req: RiskFactorRequest): Promise<RiskFactorResponse>; Difference：1010800001,1010800004,1010800005,1010800006,1010800007,801 | Class Name：safetyDetect； API declaration：function queryRiskFactors(req: RiskFactorRequest): Promise<RiskFactorResponse>; Difference：1010800004,1010800005,1010800006,1010800007,1010800011,801 | api/@hms.security.safetyDetect.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace contentTrustVerify Difference：declare namespace contentTrustVerify | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：export enum ImageFormat Difference：export enum ImageFormat | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageFormat； API declaration：IMAGE_TYPE_JPEG = 0 Difference：IMAGE_TYPE_JPEG = 0 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageFormat； API declaration：IMAGE_TYPE_DNG = 1 Difference：IMAGE_TYPE_DNG = 1 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageFormat； API declaration：IMAGE_TYPE_HEIF = 2 Difference：IMAGE_TYPE_HEIF = 2 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：export enum ImageBufferFormat Difference：export enum ImageBufferFormat | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageBufferFormat； API declaration：IMAGE_DATA_TYPE_DATAFLOW = 0 Difference：IMAGE_DATA_TYPE_DATAFLOW = 0 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageBufferFormat； API declaration：IMAGE_DATA_TYPE_URL = 1 Difference：IMAGE_DATA_TYPE_URL = 1 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：export enum BufferType Difference：export enum BufferType | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：BufferType； API declaration：BUFFER_TYPE_DATA = 0 Difference：BUFFER_TYPE_DATA = 0 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：BufferType； API declaration：BUFFER_TYPE_URL = 1 Difference：BUFFER_TYPE_URL = 1 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：export enum ContentTrustCredentialsErrorCode Difference：export enum ContentTrustCredentialsErrorCode | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_BAD_IMAGE_TYPE = 1027200001 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_BAD_IMAGE_TYPE = 1027200001 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_OUT_OF_STORE = 1027200002 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_OUT_OF_STORE = 1027200002 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_WRONG_SIGN_CERT_PARAM = 1027200003 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_WRONG_SIGN_CERT_PARAM = 1027200003 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_CHECK_IMAGE_HASH_FAILED = 1027200004 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_CHECK_IMAGE_HASH_FAILED = 1027200004 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_SIGN_FAILED = 1027200005 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_SIGN_FAILED = 1027200005 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_VERIFY_FAILED = 1027200006 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_VERIFY_FAILED = 1027200006 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_NO_SIGN_ASSERTION = 1027200007 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_NO_SIGN_ASSERTION = 1027200007 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_NO_SIGN_MANIFEST = 1027200008 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_NO_SIGN_MANIFEST = 1027200008 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_WRONG_CERT_CHAINS = 1027200009 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_WRONG_CERT_CHAINS = 1027200009 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_PLATFORM_NOT_SUPPORTED = 1027200010 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_PLATFORM_NOT_SUPPORTED = 1027200010 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_BAD_METADATA = 1027200011 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_BAD_METADATA = 1027200011 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_CLAIM_INVALID = 1027200012 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_CLAIM_INVALID = 1027200012 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_FILE_OPERATION_FAILED = 1027200013 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_FILE_OPERATION_FAILED = 1027200013 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ContentTrustCredentialsErrorCode； API declaration：CONTENT_TRUST_CREDENTIAL_ERROR_ILLEGAL_ARGUMENT = 1027200014 Difference：CONTENT_TRUST_CREDENTIAL_ERROR_ILLEGAL_ARGUMENT = 1027200014 | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：export interface ImageAuthData Difference：export interface ImageAuthData | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageAuthData； API declaration：buffer: Uint8Array; Difference：buffer: Uint8Array; | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageAuthData； API declaration：imageSize: number; Difference：imageSize: number; | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageAuthData； API declaration：bufferType: BufferType; Difference：bufferType: BufferType; | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：ImageAuthData； API declaration：imageFormat: ImageFormat; Difference：imageFormat: ImageFormat; | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：function hasImageSignature(data: ImageAuthData): Promise<boolean>; Difference：function hasImageSignature(data: ImageAuthData): Promise<boolean>; | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：function verifyImageSignature(data: ImageAuthData): Promise<Uint8Array>; Difference：function verifyImageSignature(data: ImageAuthData): Promise<Uint8Array>; | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：contentTrustVerify； API declaration：function parseImageMetadata(manifests: Uint8Array): Promise<string>; Difference：function parseImageMetadata(manifests: Uint8Array): Promise<string>; | api/@hms.security.MediaAuthVerify.d.ts |
| API added | NA | Class Name：securityAudit； API declaration：function newAuthClient(callback: Callback<AuditEvent>, configuration: AuthClientConfiguration): AuthClient; Difference：function newAuthClient(callback: Callback<AuditEvent>, configuration: AuthClientConfiguration): AuthClient; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：BLUETOOTH_INTERCEPTED = 0x03000200 Difference：BLUETOOTH_INTERCEPTED = 0x03000200 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：DISC_BURNING = 0x0F000004 Difference：DISC_BURNING = 0x0F000004 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：MEDIA_FILE_ACCESS = 0x0F000005 Difference：MEDIA_FILE_ACCESS = 0x0F000005 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：ACCOUNT_MANAGEMENT = 0x10000103 Difference：ACCOUNT_MANAGEMENT = 0x10000103 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：DEVICE_POWER_ON = 0x16000001 Difference：DEVICE_POWER_ON = 0x16000001 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：DEVICE_POWER_OFF = 0x16000002 Difference：DEVICE_POWER_OFF = 0x16000002 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：AUDIO_INTERFACE_ACCESS = 0x1A000001 Difference：AUDIO_INTERFACE_ACCESS = 0x1A000001 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：VIDEO_INTERFACE_ACCESS = 0x1A000002 Difference：VIDEO_INTERFACE_ACCESS = 0x1A000002 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：NotifyEvent； API declaration：SERIAL_PORT_INTERCEPTED = 0x30000101 Difference：SERIAL_PORT_INTERCEPTED = 0x30000101 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：AuthEvent； API declaration：PROCESS_EXEC = 0x1C801400 Difference：PROCESS_EXEC = 0x1C801400 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：AuthEvent； API declaration：FILE_READ_END = 0x1C801106 Difference：FILE_READ_END = 0x1C801106 | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：securityAudit； API declaration：interface AuthClientConfiguration Difference：interface AuthClientConfiguration | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：AuthClientConfiguration； API declaration：timeoutAuthResult: AuthResult; Difference：timeoutAuthResult: AuthResult; | api/@hms.security.securityAudit.d.ts |
| API added | NA | Class Name：securityAudit； API declaration：function acquireAllAuthClientsInfo(): string; Difference：function acquireAllAuthClientsInfo(): string; | api/@hms.security.securityAudit.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.security.MediaAuthVerify.d.ts Difference：DeviceSecurityKit | api/@hms.security.MediaAuthVerify.d.ts |
