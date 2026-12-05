---
title: "Calendar Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-calendarkit-6003
fileName: js-apidiff-calendarkit-6003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta3引入的API"
updated: "2026-11-30 09:44:19"
---
# Calendar Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 权限变更 | 类名：CalendarManager； API声明：createCalendar(calendarAccount: CalendarAccount): Promise<Calendar>; 差异内容：ohos.permission.WRITE_CALENDAR | 类名：CalendarManager； API声明：createCalendar(calendarAccount: CalendarAccount): Promise<Calendar>; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：createCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; 差异内容：ohos.permission.WRITE_CALENDAR | 类名：CalendarManager； API声明：createCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：deleteCalendar(calendar: Calendar): Promise<void>; 差异内容：ohos.permission.WRITE_CALENDAR | 类名：CalendarManager； API声明：deleteCalendar(calendar: Calendar): Promise<void>; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：deleteCalendar(calendar: Calendar, callback: AsyncCallback<void>): void; 差异内容：ohos.permission.WRITE_CALENDAR | 类名：CalendarManager； API声明：deleteCalendar(calendar: Calendar, callback: AsyncCallback<void>): void; 差异内容：ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：getCalendar(calendarAccount?: CalendarAccount): Promise<Calendar>; 差异内容：ohos.permission.READ_CALENDAR | 类名：CalendarManager； API声明：getCalendar(calendarAccount?: CalendarAccount): Promise<Calendar>; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：getCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; 差异内容：ohos.permission.READ_CALENDAR | 类名：CalendarManager； API声明：getCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：getCalendar(callback: AsyncCallback<Calendar>): void; 差异内容：ohos.permission.READ_CALENDAR | 类名：CalendarManager； API声明：getCalendar(callback: AsyncCallback<Calendar>): void; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：getAllCalendars(): Promise<Calendar[]>; 差异内容：ohos.permission.READ_CALENDAR | 类名：CalendarManager； API声明：getAllCalendars(): Promise<Calendar[]>; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| 权限变更 | 类名：CalendarManager； API声明：getAllCalendars(callback: AsyncCallback<Calendar[]>): void; 差异内容：ohos.permission.READ_CALENDAR | 类名：CalendarManager； API声明：getAllCalendars(callback: AsyncCallback<Calendar[]>): void; 差异内容：ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
