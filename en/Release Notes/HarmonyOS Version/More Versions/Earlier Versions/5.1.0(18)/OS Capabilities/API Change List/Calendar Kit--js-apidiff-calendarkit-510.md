---
title: "Calendar Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-calendarkit-510
fileName: js-apidiff-calendarkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:11"
---
# Calendar Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: calendarManager; API declaration: export enum AttendeeType Difference: export enum AttendeeType | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeType; API declaration: REQUIRED = 1 Difference: REQUIRED = 1 | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeType; API declaration: OPTIONAL = 2 Difference: OPTIONAL = 2 | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeType; API declaration: RESOURCE = 3 Difference: RESOURCE = 3 | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: calendarManager; API declaration: export enum AttendeeStatus Difference: export enum AttendeeStatus | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeStatus; API declaration: UNKNOWN = 0 Difference: UNKNOWN = 0 | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeStatus; API declaration: TENTATIVE = 1 Difference: TENTATIVE = 1 | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeStatus; API declaration: ACCEPTED = 2 Difference: ACCEPTED = 2 | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeStatus; API declaration: DECLINED = 3 Difference: DECLINED = 3 | api/@ohos.calendarManager.d.ts |
| API added | NA | Class Name: AttendeeStatus; API declaration: UNRESPONSIVE = 4 Difference: UNRESPONSIVE = 4 | api/@ohos.calendarManager.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Calendar; API declaration: queryEventInstances(start: number, end: number, ids?: number[], eventKey?: (keyof Event)[]): Promise<Event[]>; Difference: queryEventInstances(start: number, end: number, ids?: number[], eventKey?: (keyof Event)[]): Promise<Event[]>; | api/@ohos.calendarManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Event; API declaration: instanceStartTime?: number; Difference: instanceStartTime?: number; | api/@ohos.calendarManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Event; API declaration: instanceEndTime?: number; Difference: instanceEndTime?: number; | api/@ohos.calendarManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Attendee; API declaration: type?: AttendeeType; Difference: type?: AttendeeType; | api/@ohos.calendarManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Attendee; API declaration: status?: AttendeeStatus; Difference: status?: AttendeeStatus; | api/@ohos.calendarManager.d.ts |
