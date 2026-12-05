---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-6001
fileName: js-apidiff-devicesecuritykit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:12"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace dlpAntiPeep Difference: declare namespace dlpAntiPeep | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: enum DlpAntiPeepStatus Difference: enum DlpAntiPeepStatus | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: DlpAntiPeepStatus; API declaration: PASS = 0 Difference: PASS = 0 | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: DlpAntiPeepStatus; API declaration: HIDE = 1 Difference: HIDE = 1 | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: function isDlpAntiPeepSwitchOn(): Promise<boolean>; Difference: function isDlpAntiPeepSwitchOn(): Promise<boolean>; | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: function on(type: 'dlpAntiPeep', callback: Callback<DlpAntiPeepStatus>): void; Difference: function on(type: 'dlpAntiPeep', callback: Callback<DlpAntiPeepStatus>): void; | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: function off(type: 'dlpAntiPeep', callback?: Callback<DlpAntiPeepStatus>): void; Difference: function off(type: 'dlpAntiPeep', callback?: Callback<DlpAntiPeepStatus>): void; | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: function getDlpAntiPeepInfo(): DlpAntiPeepStatus; Difference: function getDlpAntiPeepInfo(): DlpAntiPeepStatus; | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: dlpAntiPeep; API declaration: function passDlpAntiPeepInfo(): void; Difference: function passDlpAntiPeepInfo(): void; | api/@hms.security.dlpAntiPeep.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace trustedAuthentication Difference: declare namespace trustedAuthentication | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export enum AuthType Difference: export enum AuthType | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthType; API declaration: AUTH_TYPE_FACE = 2 Difference: AUTH_TYPE_FACE = 2 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthType; API declaration: AUTH_TYPE_FINGERPRINT = 4 Difference: AUTH_TYPE_FINGERPRINT = 4 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthType; API declaration: AUTH_TYPE_TUI_PIN = 32 Difference: AUTH_TYPE_TUI_PIN = 32 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export enum PasswordType Difference: export enum PasswordType | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: PasswordType; API declaration: PASSWORD_TYPE_DIGITAL = 0 Difference: PASSWORD_TYPE_DIGITAL = 0 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: PasswordType; API declaration: PASSWORD_TYPE_MIXED = 1 Difference: PASSWORD_TYPE_MIXED = 1 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export enum OperateType Difference: export enum OperateType | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: OperateType; API declaration: OPERATE_TYPE_BIOMETRIC_AUTH = 1 Difference: OPERATE_TYPE_BIOMETRIC_AUTH = 1 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: OperateType; API declaration: OPERATE_TYPE_CONTENT_AUTH = 2 Difference: OPERATE_TYPE_CONTENT_AUTH = 2 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export enum TrustedAuthErrorCode Difference: export enum TrustedAuthErrorCode | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_NO_PERMISSION = 1019100001 Difference: TRUSTED_AUTH_ERROR_NO_PERMISSION = 1019100001 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_ILLEGAL_ARGUMENT = 1019100002 Difference: TRUSTED_AUTH_ERROR_ILLEGAL_ARGUMENT = 1019100002 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_PWD_LIMIT_REACHED = 1019100003 Difference: TRUSTED_AUTH_ERROR_PWD_LIMIT_REACHED = 1019100003 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_PWD_DELETE_FAILED = 1019100004 Difference: TRUSTED_AUTH_ERROR_PWD_DELETE_FAILED = 1019100004 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_VERIFY_FAILED = 1019100005 Difference: TRUSTED_AUTH_ERROR_VERIFY_FAILED = 1019100005 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_CHECK_CONFIRM_TEXT_FAILED = 1019100006 Difference: TRUSTED_AUTH_ERROR_CHECK_CONFIRM_TEXT_FAILED = 1019100006 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_NOT_SUPPORT_IMAGE = 1019100007 Difference: TRUSTED_AUTH_ERROR_NOT_SUPPORT_IMAGE = 1019100007 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_USER_REQ_CANCEL = 1019100008 Difference: TRUSTED_AUTH_ERROR_USER_REQ_CANCEL = 1019100008 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_EXPORT_DATA_FAILED = 1019100009 Difference: TRUSTED_AUTH_ERROR_EXPORT_DATA_FAILED = 1019100009 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_IMPORT_DATA_FAILED = 1019100010 Difference: TRUSTED_AUTH_ERROR_IMPORT_DATA_FAILED = 1019100010 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_INVALID_CONTENT = 1019100011 Difference: TRUSTED_AUTH_ERROR_INVALID_CONTENT = 1019100011 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_INVALID_AUTH_ID = 1019100012 Difference: TRUSTED_AUTH_ERROR_INVALID_AUTH_ID = 1019100012 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_SET_PWD_FAILED = 1019100013 Difference: TRUSTED_AUTH_ERROR_SET_PWD_FAILED = 1019100013 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_MODIFY_PWD_FAILED = 1019100014 Difference: TRUSTED_AUTH_ERROR_MODIFY_PWD_FAILED = 1019100014 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_ERROR_BIO_RESIGN_FAILED = 1019100015 Difference: TRUSTED_AUTH_ERROR_BIO_RESIGN_FAILED = 1019100015 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TrustedAuthErrorCode; API declaration: TRUSTED_AUTH_FEATURE_INITIALIZATION_FAILED = 1019100016 Difference: TRUSTED_AUTH_FEATURE_INITIALIZATION_FAILED = 1019100016 | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export interface PasswordInfo Difference: export interface PasswordInfo | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: PasswordInfo; API declaration: pwdType: PasswordType; Difference: pwdType: PasswordType; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: PasswordInfo; API declaration: pwdMaxLength: number; Difference: pwdMaxLength: number; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: PasswordInfo; API declaration: pwdMinLength: number; Difference: pwdMinLength: number; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: PasswordInfo; API declaration: maxAuthFailCount: number; Difference: maxAuthFailCount: number; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export interface AuthReqParams Difference: export interface AuthReqParams | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthReqParams; API declaration: reqType: AuthType; Difference: reqType: AuthType; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthReqParams; API declaration: authContent: Array<string>; Difference: authContent: Array<string>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export interface TUILable Difference: export interface TUILable | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TUILable; API declaration: image: ArrayBuffer; Difference: image: ArrayBuffer; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TUILable; API declaration: title: string; Difference: title: string; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export interface AuthToken Difference: export interface AuthToken | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthToken; API declaration: authToken: Uint8Array; Difference: authToken: Uint8Array; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export interface AuthInfo Difference: export interface AuthInfo | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthInfo; API declaration: authToken: Uint8Array; Difference: authToken: Uint8Array; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: AuthInfo; API declaration: authID: bigint; Difference: authID: bigint; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: export interface TextCheckResult Difference: export interface TextCheckResult | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TextCheckResult; API declaration: result: number; Difference: result: number; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: TextCheckResult; API declaration: lastIndex: number; Difference: lastIndex: number; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function enableTrustedAuthentication(challenge: Uint8Array, pwdInfo: PasswordInfo, label: TUILable): Promise<AuthInfo>; Difference: function enableTrustedAuthentication(challenge: Uint8Array, pwdInfo: PasswordInfo, label: TUILable): Promise<AuthInfo>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function modifyTrustedAuthenticationPwd(challenge: Uint8Array, pwdInfo: PasswordInfo, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: function modifyTrustedAuthenticationPwd(challenge: Uint8Array, pwdInfo: PasswordInfo, authID: bigint, label: TUILable): Promise<AuthToken>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function disableTrustedAuthentication(challenge: Uint8Array, needAuth: boolean, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: function disableTrustedAuthentication(challenge: Uint8Array, needAuth: boolean, authID: bigint, label: TUILable): Promise<AuthToken>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function trustedAuthentication(challenge: Uint8Array, authID: bigint, label: TUILable): Promise<AuthToken>; Difference: function trustedAuthentication(challenge: Uint8Array, authID: bigint, label: TUILable): Promise<AuthToken>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function procContentAuthentication(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken>; Difference: function procContentAuthentication(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function getBiometricAuthToken(operType: OperateType, tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken>; Difference: function getBiometricAuthToken(operType: OperateType, tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function importData(data: ArrayBuffer, authID: bigint): Promise<void>; Difference: function importData(data: ArrayBuffer, authID: bigint): Promise<void>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function exportData(authID: bigint, label: TUILable): Promise<ArrayBuffer>; Difference: function exportData(authID: bigint, label: TUILable): Promise<ArrayBuffer>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: trustedAuthentication; API declaration: function checkConfirmUITextFormat(text: string): Promise<TextCheckResult>; Difference: function checkConfirmUITextFormat(text: string): Promise<TextCheckResult>; | api/@hms.security.trustedAuthentication.d.ts |
| API added | NA | Class Name: safetyDetect; API declaration: function checkSysIntegrityEnhanced(req: SysIntegrityRequest): Promise<SysIntegrityResponse>; Difference: function checkSysIntegrityEnhanced(req: SysIntegrityRequest): Promise<SysIntegrityResponse>; | api/@hms.security.safetyDetect.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.security.dlpAntiPeep.d.ts Difference: DeviceSecurityKit | api/@hms.security.dlpAntiPeep.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.security.trustedAuthentication.d.ts Difference: DeviceSecurityKit | api/@hms.security.trustedAuthentication.d.ts |
