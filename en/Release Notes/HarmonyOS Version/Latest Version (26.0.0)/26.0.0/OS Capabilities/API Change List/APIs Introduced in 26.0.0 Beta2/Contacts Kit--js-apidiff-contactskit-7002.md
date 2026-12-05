---
title: "Contacts Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-contactskit-7002
fileName: js-apidiff-contactskit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Contacts Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：contact； API declaration：function syncContacts(context: Context, mode: ContactSyncMode, progress: ContactSyncProgress, contacts: Array<Contact>): Promise<Array<number>>; Difference：function syncContacts(context: Context, mode: ContactSyncMode, progress: ContactSyncProgress, contacts: Array<Contact>): Promise<Array<number>>; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：contact； API declaration：function queryContactSyncInfo(context: Context): Promise<Array<ContactSyncInfo>>; Difference：function queryContactSyncInfo(context: Context): Promise<Array<ContactSyncInfo>>; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：contact； API declaration：function importContactsViaUI(context: Context, contacts: Array<Contact>): Promise<Array<number>>; Difference：function importContactsViaUI(context: Context, contacts: Array<Contact>): Promise<Array<number>>; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：contact； API declaration：enum ContactSyncMode Difference：enum ContactSyncMode | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncMode； API declaration：MODE_INCREMENTAL = 1 Difference：MODE_INCREMENTAL = 1 | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncMode； API declaration：MODE_CLOUD_BASED = 2 Difference：MODE_CLOUD_BASED = 2 | api/@ohos.contact.d.ts |
| API added | NA | Class Name：contact； API declaration：interface ContactSyncProgress Difference：interface ContactSyncProgress | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncProgress； API declaration：syncId: number; Difference：syncId: number; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncProgress； API declaration：currentBatch: number; Difference：currentBatch: number; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncProgress； API declaration：totalBatches: number; Difference：totalBatches: number; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：contact； API declaration：interface ContactSyncInfo Difference：interface ContactSyncInfo | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncInfo； API declaration：mode: ContactSyncMode; Difference：mode: ContactSyncMode; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncInfo； API declaration：syncId: number; Difference：syncId: number; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncInfo； API declaration：completedBatches: Array<number>; Difference：completedBatches: Array<number>; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncInfo； API declaration：totalBatches: number; Difference：totalBatches: number; | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSyncInfo； API declaration：lastSyncTime: number; Difference：lastSyncTime: number; | api/@ohos.contact.d.ts |
