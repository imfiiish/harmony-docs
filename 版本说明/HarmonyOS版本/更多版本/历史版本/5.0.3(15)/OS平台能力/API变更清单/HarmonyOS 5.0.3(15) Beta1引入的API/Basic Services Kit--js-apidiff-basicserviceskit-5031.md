---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-basicserviceskit-5031
fileName: js-apidiff-basicserviceskit-5031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.3(15) > OS平台能力 > API变更清单 > HarmonyOS 5.0.3(15) Beta1引入的API"
updated: "2026-11-30 09:44:36"
---
# Basic Services Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：AccountManager； API声明：getForegroundOsAccountLocalId(): Promise<number>; 差异内容：getForegroundOsAccountLocalId(): Promise<number>; | api/@ohos.account.osAccount.d.ts |
| 新增API | NA | 类名：AccountManager； API声明：getOsAccountDomainInfo(localId: number): Promise<DomainAccountInfo>; 差异内容：getOsAccountDomainInfo(localId: number): Promise<DomainAccountInfo>; | api/@ohos.account.osAccount.d.ts |
| 新增API | NA | 类名：agent； API声明： interface Notification 差异内容： interface Notification | api/@ohos.request.d.ts |
| 新增API | NA | 类名：Notification； API声明：title?: string; 差异内容：title?: string; | api/@ohos.request.d.ts |
| 新增API | NA | 类名：Notification； API声明：text?: string; 差异内容：text?: string; | api/@ohos.request.d.ts |
| 新增API | NA | 类名：Config； API声明：notification?: Notification; 差异内容：notification?: Notification; | api/@ohos.request.d.ts |
| 新增API | NA | 类名：agent； API声明： interface GroupConfig 差异内容： interface GroupConfig | api/@ohos.request.d.ts |
| 新增API | NA | 类名：GroupConfig； API声明：gauge?: boolean; 差异内容：gauge?: boolean; | api/@ohos.request.d.ts |
| 新增API | NA | 类名：GroupConfig； API声明：notification: Notification; 差异内容：notification: Notification; | api/@ohos.request.d.ts |
| 新增API | NA | 类名：agent； API声明：function createGroup(config: GroupConfig): Promise<string>; 差异内容：function createGroup(config: GroupConfig): Promise<string>; | api/@ohos.request.d.ts |
| 新增API | NA | 类名：agent； API声明：function attachGroup(gid: string, tids: string[]): Promise<void>; 差异内容：function attachGroup(gid: string, tids: string[]): Promise<void>; | api/@ohos.request.d.ts |
| 新增API | NA | 类名：agent； API声明：function deleteGroup(gid: string): Promise<void>; 差异内容：function deleteGroup(gid: string): Promise<void>; | api/@ohos.request.d.ts |
