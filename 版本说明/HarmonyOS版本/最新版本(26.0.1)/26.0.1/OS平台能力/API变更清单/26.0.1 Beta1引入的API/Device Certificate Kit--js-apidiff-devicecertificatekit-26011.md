---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-26011
fileName: js-apidiff-devicecertificatekit-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# Device Certificate Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：declare class UkeyAuthExtensionAbility 差异内容：declare class UkeyAuthExtensionAbility | api/@ohos.security.UkeyAuthExtensionAbility.d.ts |
| 新增API | NA | 类名：UkeyAuthExtensionAbility； API声明：context: UkeyAuthExtensionContext; 差异内容：context: UkeyAuthExtensionContext; | api/@ohos.security.UkeyAuthExtensionAbility.d.ts |
| 新增API | NA | 类名：UkeyAuthExtensionAbility； API声明：onCreate(launchParam: AbilityConstant.LaunchParam): void; 差异内容：onCreate(launchParam: AbilityConstant.LaunchParam): void; | api/@ohos.security.UkeyAuthExtensionAbility.d.ts |
| 新增API | NA | 类名：UkeyAuthExtensionAbility； API声明：onSessionCreate(want: Want, session: UIExtensionContentSession): void; 差异内容：onSessionCreate(want: Want, session: UIExtensionContentSession): void; | api/@ohos.security.UkeyAuthExtensionAbility.d.ts |
| 新增API | NA | 类名：UkeyAuthExtensionAbility； API声明：onSessionDestroy(session: UIExtensionContentSession): void; 差异内容：onSessionDestroy(session: UIExtensionContentSession): void; | api/@ohos.security.UkeyAuthExtensionAbility.d.ts |
| 新增API | NA | 类名：UkeyAuthExtensionAbility； API声明：onDestroy(): void \| Promise<void>; 差异内容：onDestroy(): void \| Promise<void>; | api/@ohos.security.UkeyAuthExtensionAbility.d.ts |
| 新增API | NA | 类名：global； API声明：declare class UkeyAuthExtensionContext 差异内容：declare class UkeyAuthExtensionContext | api/@ohos.security.UkeyAuthExtensionContext.d.ts |
| 新增API | NA | 类名：UkeyAuthExtensionContext； API声明：terminateSelf(): Promise<void>; 差异内容：terminateSelf(): Promise<void>; | api/@ohos.security.UkeyAuthExtensionContext.d.ts |
| 新增API | NA | 类名：UkeyAuthExtensionContext； API声明：terminateSelfWithResult(parameter: AbilityResult): Promise<void>; 差异内容：terminateSelfWithResult(parameter: AbilityResult): Promise<void>; | api/@ohos.security.UkeyAuthExtensionContext.d.ts |
| 新增API | NA | 类名：CertificateDialogErrorCode； API声明：ERROR_OPERATION_TIMEOUT = 29700009 差异内容：ERROR_OPERATION_TIMEOUT = 29700009 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：CertificateDialogErrorCode； API声明：ERROR_NOT_CONCURRENT_SUPPORT = 29700010 差异内容：ERROR_NOT_CONCURRENT_SUPPORT = 29700010 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：UkeyAuthRequest； API声明：customData?: Uint8Array; 差异内容：customData?: Uint8Array; | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：UkeyAuthRequest； API声明：timeoutDuration?: number; 差异内容：timeoutDuration?: number; | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：certificateManagerDialog； API声明：function openAuthDialogForUkeyProvider(dialogInfo: UkeyAuthDialogInfo, ukeyAuthRequest: UkeyAuthRequest): Promise<void>; 差异内容：function openAuthDialogForUkeyProvider(dialogInfo: UkeyAuthDialogInfo, ukeyAuthRequest: UkeyAuthRequest): Promise<void>; | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：certificateManagerDialog； API声明：export enum AbilityType 差异内容：export enum AbilityType | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：AbilityType； API声明：UKEY_AUTH_EXTENSION_ABILITY = 1 差异内容：UKEY_AUTH_EXTENSION_ABILITY = 1 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：certificateManagerDialog； API声明：export interface UkeyAuthDialogInfo 差异内容：export interface UkeyAuthDialogInfo | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：UkeyAuthDialogInfo； API声明：abilityType: AbilityType; 差异内容：abilityType: AbilityType; | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：UkeyAuthDialogInfo； API声明：abilityName: string; 差异内容：abilityName: string; | api/@ohos.security.certManagerDialog.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@ohos.security.UkeyAuthExtensionAbility.d.ts 差异内容：DeviceCertificateKit | api/@ohos.security.UkeyAuthExtensionAbility.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@ohos.security.UkeyAuthExtensionContext.d.ts 差异内容：DeviceCertificateKit | api/@ohos.security.UkeyAuthExtensionContext.d.ts |
