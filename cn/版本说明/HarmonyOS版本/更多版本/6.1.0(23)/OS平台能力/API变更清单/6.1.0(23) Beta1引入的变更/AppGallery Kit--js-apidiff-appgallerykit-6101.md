---
title: "AppGallery Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-appgallerykit-6101
fileName: js-apidiff-appgallerykit-6101
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.0(23) > OS平台能力 > API变更清单 > 6.1.0(23) Beta1引入的变更"
updated: "2026-11-30 09:44:16"
---
# AppGallery Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：export enum AppPrivacyMgmtType 差异内容：NA | 类名：privacyManager； API声明：export enum AppPrivacyMgmtType 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyMgmtType； API声明：UNSUPPORTED = 0 差异内容：NA | 类名：AppPrivacyMgmtType； API声明：UNSUPPORTED = 0 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyMgmtType； API声明：FULL_MODE = 1 差异内容：NA | 类名：AppPrivacyMgmtType； API声明：FULL_MODE = 1 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：export enum AppPrivacyLinkType 差异内容：NA | 类名：privacyManager； API声明：export enum AppPrivacyLinkType 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyLinkType； API声明：PRIVACY_STATEMENT_LINK = 1 差异内容：NA | 类名：AppPrivacyLinkType； API声明：PRIVACY_STATEMENT_LINK = 1 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyLinkType； API声明：USER_AGREEMENT_LINK = 2 差异内容：NA | 类名：AppPrivacyLinkType； API声明：USER_AGREEMENT_LINK = 2 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：export interface AppPrivacyMgmtInfo 差异内容：NA | 类名：privacyManager； API声明：export interface AppPrivacyMgmtInfo 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyMgmtInfo； API声明：readonly type: AppPrivacyMgmtType; 差异内容：NA | 类名：AppPrivacyMgmtInfo； API声明：readonly type: AppPrivacyMgmtType; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyMgmtInfo； API声明：readonly privacyInfo: AppPrivacyLink[]; 差异内容：NA | 类名：AppPrivacyMgmtInfo； API声明：readonly privacyInfo: AppPrivacyLink[]; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：export interface AppPrivacyLink 差异内容：NA | 类名：privacyManager； API声明：export interface AppPrivacyLink 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyLink； API声明：readonly type: AppPrivacyLinkType; 差异内容：NA | 类名：AppPrivacyLink； API声明：readonly type: AppPrivacyLinkType; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyLink； API声明：readonly versionCode: number; 差异内容：NA | 类名：AppPrivacyLink； API声明：readonly versionCode: number; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyLink； API声明：readonly url: string; 差异内容：NA | 类名：AppPrivacyLink； API声明：readonly url: string; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyLink； API声明：readonly id: string; 差异内容：NA | 类名：AppPrivacyLink； API声明：readonly id: string; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：AppPrivacyLink； API声明：readonly name?: string; 差异内容：NA | 类名：AppPrivacyLink； API声明：readonly name?: string; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：export interface ConsentResult 差异内容：NA | 类名：privacyManager； API声明：export interface ConsentResult 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：ConsentResult； API声明：readonly results: AppPrivacyResult[]; 差异内容：NA | 类名：ConsentResult； API声明：readonly results: AppPrivacyResult[]; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：function getAppPrivacyMgmtInfo(): AppPrivacyMgmtInfo; 差异内容：NA | 类名：privacyManager； API声明：function getAppPrivacyMgmtInfo(): AppPrivacyMgmtInfo; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：function disableService(): void; 差异内容：NA | 类名：privacyManager； API声明：function disableService(): void; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
| API从不支持元服务到支持元服务 | 类名：privacyManager； API声明：function requestAppPrivacyConsent(context: common.UIAbilityContext): Promise<ConsentResult>; 差异内容：NA | 类名：privacyManager； API声明：function requestAppPrivacyConsent(context: common.UIAbilityContext): Promise<ConsentResult>; 差异内容：atomicservice | api/@hms.core.appgalleryservice.privacyManager.d.ts |
