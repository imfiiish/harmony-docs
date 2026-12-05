---
title: "Contacts Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-contactskit-7002
fileName: js-apidiff-contactskit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:19"
---
# Contacts Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：contact； API声明：function syncContacts(context: Context, mode: ContactSyncMode, progress: ContactSyncProgress, contacts: Array<Contact>): Promise<Array<number>>; 差异内容：function syncContacts(context: Context, mode: ContactSyncMode, progress: ContactSyncProgress, contacts: Array<Contact>): Promise<Array<number>>; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：contact； API声明：function queryContactSyncInfo(context: Context): Promise<Array<ContactSyncInfo>>; 差异内容：function queryContactSyncInfo(context: Context): Promise<Array<ContactSyncInfo>>; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：contact； API声明：function importContactsViaUI(context: Context, contacts: Array<Contact>): Promise<Array<number>>; 差异内容：function importContactsViaUI(context: Context, contacts: Array<Contact>): Promise<Array<number>>; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：contact； API声明：enum ContactSyncMode 差异内容：enum ContactSyncMode | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncMode； API声明：MODE_INCREMENTAL = 1 差异内容：MODE_INCREMENTAL = 1 | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncMode； API声明：MODE_CLOUD_BASED = 2 差异内容：MODE_CLOUD_BASED = 2 | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：contact； API声明：interface ContactSyncProgress 差异内容：interface ContactSyncProgress | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncProgress； API声明：syncId: number; 差异内容：syncId: number; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncProgress； API声明：currentBatch: number; 差异内容：currentBatch: number; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncProgress； API声明：totalBatches: number; 差异内容：totalBatches: number; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：contact； API声明：interface ContactSyncInfo 差异内容：interface ContactSyncInfo | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncInfo； API声明：mode: ContactSyncMode; 差异内容：mode: ContactSyncMode; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncInfo； API声明：syncId: number; 差异内容：syncId: number; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncInfo； API声明：completedBatches: Array<number>; 差异内容：completedBatches: Array<number>; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncInfo； API声明：totalBatches: number; 差异内容：totalBatches: number; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSyncInfo； API声明：lastSyncTime: number; 差异内容：lastSyncTime: number; | api/@ohos.contact.d.ts |
