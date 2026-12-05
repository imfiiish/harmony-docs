---
title: "Contacts Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-contactskit-26012
fileName: js-apidiff-contactskit-26012
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Release引入的API"
updated: "2026-11-30 09:44:42"
---
# Contacts Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：Contact； API声明：events?: Event[]; 差异内容：NA | 类名：Contact； API声明：events?: Event[]; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：contact； API声明：class Event 差异内容：NA | 类名：contact； API声明：class Event 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：static readonly CUSTOM_LABEL: 0; 差异内容：NA | 类名：Event； API声明：static readonly CUSTOM_LABEL: 0; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：static readonly EVENT_ANNIVERSARY: 1; 差异内容：NA | 类名：Event； API声明：static readonly EVENT_ANNIVERSARY: 1; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：static readonly EVENT_OTHER: 2; 差异内容：NA | 类名：Event； API声明：static readonly EVENT_OTHER: 2; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：static readonly EVENT_BIRTHDAY: 3; 差异内容：NA | 类名：Event； API声明：static readonly EVENT_BIRTHDAY: 3; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：static readonly INVALID_LABEL_ID: -1; 差异内容：NA | 类名：Event； API声明：static readonly INVALID_LABEL_ID: -1; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：eventDate: string; 差异内容：NA | 类名：Event； API声明：eventDate: string; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：labelName?: string; 差异内容：NA | 类名：Event； API声明：labelName?: string; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| API废弃版本变更 | 类名：Event； API声明：labelId?: number; 差异内容：NA | 类名：Event； API声明：labelId?: number; 差异内容：26.0.1 | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：Contact； API声明：significantDates?: SignificantDate[]; 差异内容：significantDates?: SignificantDate[]; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：contact； API声明：class SignificantDate 差异内容：class SignificantDate | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：SignificantDate； API声明：dateType: SignificantDateType; 差异内容：dateType: SignificantDateType; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：SignificantDate； API声明：dateValue: string; 差异内容：dateValue: string; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：SignificantDate； API声明：dateName?: string; 差异内容：dateName?: string; | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：contact； API声明：enum SignificantDateType 差异内容：enum SignificantDateType | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：SignificantDateType； API声明：DATE_TYPE_OTHER = 0 差异内容：DATE_TYPE_OTHER = 0 | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：SignificantDateType； API声明：DATE_TYPE_BIRTHDAY = 1 差异内容：DATE_TYPE_BIRTHDAY = 1 | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：SignificantDateType； API声明：DATE_TYPE_LUNAR_BIRTHDAY = 2 差异内容：DATE_TYPE_LUNAR_BIRTHDAY = 2 | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：SignificantDateType； API声明：DATE_TYPE_ANNIVERSARY = 3 差异内容：DATE_TYPE_ANNIVERSARY = 3 | api/@ohos.contact.d.ts |
