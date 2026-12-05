---
title: "AppGallery Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-appgallerykit-6002
fileName: js-apidiff-appgallerykit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:10"
---
# AppGallery Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: appInfoManager; API declaration: function selectDynamicIcon(iconId: string): Promise<void>; Difference: NA | Class Name: appInfoManager; API declaration: function selectDynamicIcon(iconId: string): Promise<void>; Difference: 1006800013 | api/@hms.core.appgalleryservice.appInfoManager.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace commentManager Difference: declare namespace commentManager | api/@hms.core.appgalleryservice.commentManager.d.ts |
| API added | NA | Class Name: commentManager; API declaration: function showCommentDialog(context: common.UIExtensionContext \| common.UIAbilityContext): Promise<void>; Difference: function showCommentDialog(context: common.UIExtensionContext \| common.UIAbilityContext): Promise<void>; | api/@hms.core.appgalleryservice.commentManager.d.ts |
| API added | NA | Class Name: updateManager; API declaration: interface UpdateSessionState Difference: interface UpdateSessionState | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: UpdateSessionState; API declaration: readonly code: RequestErrorCode; Difference: readonly code: RequestErrorCode; | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: UpdateSessionState; API declaration: readonly checkUpdateResult?: CheckUpdateResult; Difference: readonly checkUpdateResult?: CheckUpdateResult; | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: updateManager; API declaration: export enum RequestErrorCode Difference: export enum RequestErrorCode | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: RequestErrorCode; API declaration: NO_UPGRADE = 0 Difference: NO_UPGRADE = 0 | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: RequestErrorCode; API declaration: NEED_UPGRADE = 1 Difference: NEED_UPGRADE = 1 | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: RequestErrorCode; API declaration: DOWNLOADED = 2 Difference: DOWNLOADED = 2 | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: updateManager; API declaration: function on(type: 'updateChange', callback: Callback<UpdateSessionState>, timeout?: number): void; Difference: function on(type: 'updateChange', callback: Callback<UpdateSessionState>, timeout?: number): void; | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API added | NA | Class Name: updateManager; API declaration: function off(type: 'updateChange', callback?: Callback<UpdateSessionState>): void; Difference: function off(type: 'updateChange', callback?: Callback<UpdateSessionState>): void; | api/@hms.core.appgalleryservice.updateManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.appgalleryservice.commentManager.d.ts Difference: AppGalleryKit | api/@hms.core.appgalleryservice.commentManager.d.ts |
| API updated to support for atomic services | Class Name: global; API declaration: declare namespace updateManager Difference: NA | Class Name: global; API declaration: declare namespace updateManager Difference: atomicservice | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API updated to support for atomic services | Class Name: updateManager; API declaration: export enum UpdateAvailableCode Difference: NA | Class Name: updateManager; API declaration: export enum UpdateAvailableCode Difference: atomicservice | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API updated to support for atomic services | Class Name: UpdateAvailableCode; API declaration: LATER_VERSION_EXIST = 1 Difference: NA | Class Name: UpdateAvailableCode; API declaration: LATER_VERSION_EXIST = 1 Difference: atomicservice | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API updated to support for atomic services | Class Name: UpdateAvailableCode; API declaration: LATER_VERSION_NOT_EXIST = 0 Difference: NA | Class Name: UpdateAvailableCode; API declaration: LATER_VERSION_NOT_EXIST = 0 Difference: atomicservice | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API updated to support for atomic services | Class Name: updateManager; API declaration: export interface CheckUpdateResult Difference: NA | Class Name: updateManager; API declaration: export interface CheckUpdateResult Difference: atomicservice | api/@hms.core.appgalleryservice.updateManager.d.ts |
| API updated to support for atomic services | Class Name: CheckUpdateResult; API declaration: readonly updateAvailable: UpdateAvailableCode; Difference: NA | Class Name: CheckUpdateResult; API declaration: readonly updateAvailable: UpdateAvailableCode; Difference: atomicservice | api/@hms.core.appgalleryservice.updateManager.d.ts |
