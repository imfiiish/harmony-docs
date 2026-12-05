---
title: "Data Protection Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-dataprotectionkit-6011
fileName: js-apidiff-dataprotectionkit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:11"
---
# Data Protection Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace identifySensitiveContent Difference: declare namespace identifySensitiveContent | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: identifySensitiveContent; API declaration: export interface Policy Difference: export interface Policy | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: Policy; API declaration: sensitiveLabel: string; Difference: sensitiveLabel: string; | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: Policy; API declaration: keywords: Array<string>; Difference: keywords: Array<string>; | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: Policy; API declaration: regex: string; Difference: regex: string; | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: identifySensitiveContent; API declaration: export interface MatchResult Difference: export interface MatchResult | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: MatchResult; API declaration: readonly sensitiveLabel: string; Difference: readonly sensitiveLabel: string; | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: MatchResult; API declaration: readonly matchContent: string; Difference: readonly matchContent: string; | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: MatchResult; API declaration: readonly matchNumber: number; Difference: readonly matchNumber: number; | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: identifySensitiveContent; API declaration: function scanFile(filePath: string, identifyPolicies: Array<Policy>): Promise<Array<MatchResult>>; Difference: function scanFile(filePath: string, identifyPolicies: Array<Policy>): Promise<Array<MatchResult>>; | api/@ohos.security.identifySensitiveContent.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export enum AccountType Difference: export enum AccountType | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: AccountType; API declaration: CLOUD_ACCOUNT = 1 Difference: CLOUD_ACCOUNT = 1 | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: AccountType; API declaration: DOMAIN_ACCOUNT = 2 Difference: DOMAIN_ACCOUNT = 2 | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: AccountType; API declaration: ENTERPRISE_ACCOUNT = 4 Difference: ENTERPRISE_ACCOUNT = 4 | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export interface AuthUser Difference: export interface AuthUser | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: AuthUser; API declaration: authAccount: string; Difference: authAccount: string; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: AuthUser; API declaration: authAccountType: AccountType; Difference: authAccountType: AccountType; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: AuthUser; API declaration: dlpFileAccess: DLPFileAccess; Difference: dlpFileAccess: DLPFileAccess; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: AuthUser; API declaration: permExpiryTime: number; Difference: permExpiryTime: number; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export interface DLPProperty Difference: export interface DLPProperty | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: ownerAccount: string; Difference: ownerAccount: string; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: ownerAccountID: string; Difference: ownerAccountID: string; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: ownerAccountType: AccountType; Difference: ownerAccountType: AccountType; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: authUserList?: Array<AuthUser>; Difference: authUserList?: Array<AuthUser>; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: contactAccount: string; Difference: contactAccount: string; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: offlineAccess: boolean; Difference: offlineAccess: boolean; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: everyoneAccessList?: Array<DLPFileAccess>; Difference: everyoneAccessList?: Array<DLPFileAccess>; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: expireTime?: number; Difference: expireTime?: number; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: actionUponExpiry?: ActionType; Difference: actionUponExpiry?: ActionType; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: fileId?: string; Difference: fileId?: string; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DLPProperty; API declaration: allowedOpenCount?: number; Difference: allowedOpenCount?: number; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export enum ActionType Difference: export enum ActionType | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: ActionType; API declaration: NOT_OPEN = 0 Difference: NOT_OPEN = 0 | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: ActionType; API declaration: OPEN = 1 Difference: OPEN = 1 | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export interface CustomProperty Difference: export interface CustomProperty | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: CustomProperty; API declaration: enterprise: string; Difference: enterprise: string; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: function generateDlpFileForEnterprise(plaintextFd: number, dlpFd: number, property: DLPProperty, customProperty: CustomProperty): Promise<void>; Difference: function generateDlpFileForEnterprise(plaintextFd: number, dlpFd: number, property: DLPProperty, customProperty: CustomProperty): Promise<void>; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: function queryDlpPolicy(dlpFd: number): Promise<string>; Difference: function queryDlpPolicy(dlpFd: number): Promise<string>; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: function decryptDlpFile(dlpFd: number, plaintextFd: number): Promise<void>; Difference: function decryptDlpFile(dlpFd: number, plaintextFd: number): Promise<void>; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export interface EnterprisePolicy Difference: export interface EnterprisePolicy | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: EnterprisePolicy; API declaration: policyString: string; Difference: policyString: string; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: function setEnterprisePolicy(policy: EnterprisePolicy): void; Difference: function setEnterprisePolicy(policy: EnterprisePolicy): void; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export interface DlpConnPlugin Difference: export interface DlpConnPlugin | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DlpConnPlugin; API declaration: connectServer(requestId: string, requestData: string, callback: Callback<string>): void; Difference: connectServer(requestId: string, requestData: string, callback: Callback<string>): void; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: dlpPermission; API declaration: export class DlpConnManager Difference: export class DlpConnManager | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DlpConnManager; API declaration: static registerPlugin(plugin: DlpConnPlugin): number; Difference: static registerPlugin(plugin: DlpConnPlugin): number; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name: DlpConnManager; API declaration: static unregisterPlugin(): void; Difference: static unregisterPlugin(): void; | api/@ohos.dlpPermission.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.security.identifySensitiveContent.d.ts Difference: DataProtectionKit | api/@ohos.security.identifySensitiveContent.d.ts |
