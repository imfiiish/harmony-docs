---
title: "Calendar Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-calendarkit-6003
fileName: js-apidiff-calendarkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:11"
---
# Calendar Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name: CalendarManager; API declaration: createCalendar(calendarAccount: CalendarAccount): Promise<Calendar>; Difference: ohos.permission.WRITE_CALENDAR | Class Name: CalendarManager; API declaration: createCalendar(calendarAccount: CalendarAccount): Promise<Calendar>; Difference: ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: createCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; Difference: ohos.permission.WRITE_CALENDAR | Class Name: CalendarManager; API declaration: createCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; Difference: ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: deleteCalendar(calendar: Calendar): Promise<void>; Difference: ohos.permission.WRITE_CALENDAR | Class Name: CalendarManager; API declaration: deleteCalendar(calendar: Calendar): Promise<void>; Difference: ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: deleteCalendar(calendar: Calendar, callback: AsyncCallback<void>): void; Difference: ohos.permission.WRITE_CALENDAR | Class Name: CalendarManager; API declaration: deleteCalendar(calendar: Calendar, callback: AsyncCallback<void>): void; Difference: ohos.permission.WRITE_CALENDAR or ohos.permission.WRITE_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: getCalendar(calendarAccount?: CalendarAccount): Promise<Calendar>; Difference: ohos.permission.READ_CALENDAR | Class Name: CalendarManager; API declaration: getCalendar(calendarAccount?: CalendarAccount): Promise<Calendar>; Difference: ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: getCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; Difference: ohos.permission.READ_CALENDAR | Class Name: CalendarManager; API declaration: getCalendar(calendarAccount: CalendarAccount, callback: AsyncCallback<Calendar>): void; Difference: ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: getCalendar(callback: AsyncCallback<Calendar>): void; Difference: ohos.permission.READ_CALENDAR | Class Name: CalendarManager; API declaration: getCalendar(callback: AsyncCallback<Calendar>): void; Difference: ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: getAllCalendars(): Promise<Calendar[]>; Difference: ohos.permission.READ_CALENDAR | Class Name: CalendarManager; API declaration: getAllCalendars(): Promise<Calendar[]>; Difference: ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
| Permission changed | Class Name: CalendarManager; API declaration: getAllCalendars(callback: AsyncCallback<Calendar[]>): void; Difference: ohos.permission.READ_CALENDAR | Class Name: CalendarManager; API declaration: getAllCalendars(callback: AsyncCallback<Calendar[]>): void; Difference: ohos.permission.READ_CALENDAR or ohos.permission.READ_WHOLE_CALENDAR | api/@ohos.calendarManager.d.ts |
