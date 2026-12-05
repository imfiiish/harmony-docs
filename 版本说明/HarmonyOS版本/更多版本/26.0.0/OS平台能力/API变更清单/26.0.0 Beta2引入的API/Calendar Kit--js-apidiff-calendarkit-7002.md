---
title: "Calendar Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-calendarkit-7002
fileName: js-apidiff-calendarkit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:19"
---
# Calendar Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 权限变更 | 类名：Calendar； API声明：addEvent(event: Event): Promise<number>; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | 类名：Calendar； API声明：addEvent(event: Event): Promise<number>; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：Calendar； API声明：addEvent(event: Event, callback: AsyncCallback<number>): void; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | 类名：Calendar； API声明：addEvent(event: Event, callback: AsyncCallback<number>): void; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：Calendar； API声明：addEvents(events: Event[]): Promise<void>; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | 类名：Calendar； API声明：addEvents(events: Event[]): Promise<void>; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：Calendar； API声明：addEvents(events: Event[], callback: AsyncCallback<void>): void; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | 类名：Calendar； API声明：addEvents(events: Event[], callback: AsyncCallback<void>): void; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：Calendar； API声明：getEvents(eventFilter?: EventFilter, eventKey?: (keyof Event)[]): Promise<Event[]>; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | 类名：Calendar； API声明：getEvents(eventFilter?: EventFilter, eventKey?: (keyof Event)[]): Promise<Event[]>; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：Calendar； API声明：getEvents(eventFilter: EventFilter, eventKey: (keyof Event)[], callback: AsyncCallback<Event[]>): void; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | 类名：Calendar； API声明：getEvents(eventFilter: EventFilter, eventKey: (keyof Event)[], callback: AsyncCallback<Event[]>): void; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：Calendar； API声明：getEvents(callback: AsyncCallback<Event[]>): void; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | 类名：Calendar； API声明：getEvents(callback: AsyncCallback<Event[]>): void; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：Calendar； API声明：queryEventInstances(start: number, end: number, ids?: number[], eventKey?: (keyof Event)[]): Promise<Event[]>; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | 类名：Calendar； API声明：queryEventInstances(start: number, end: number, ids?: number[], eventKey?: (keyof Event)[]): Promise<Event[]>; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR [since 23] | api/@ohos.calendarManager.d.ts |
| 新增API | NA | 类名：Calendar； API声明：openEventEditPage(id: number): Promise<void>; 差异内容：openEventEditPage(id: number): Promise<void>; | api/@ohos.calendarManager.d.ts |
