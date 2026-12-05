---
title: "Call Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-callservicekit-b123sp18
fileName: js-apidiff-callservicekit-b123sp18
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.2(14) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:18"
---
# Call Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明： export interface CallerInfo 差异内容： export interface CallerInfo | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：CallerInfo； API声明：contactName: string; 差异内容：contactName: string; | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：CallerInfo； API声明：employeeId?: string; 差异内容：employeeId?: string; | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：CallerInfo； API声明：department?: string; 差异内容：department?: string; | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：CallerInfo； API声明：position?: string; 差异内容：position?: string; | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：global； API声明： export default class CallerInfoQueryExtensionAbility 差异内容： export default class CallerInfoQueryExtensionAbility | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：CallerInfoQueryExtensionAbility； API声明：context: CallerInfoQueryExtensionContext; 差异内容：context: CallerInfoQueryExtensionContext; | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：CallerInfoQueryExtensionAbility； API声明：onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo>; 差异内容：onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo>; | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| 新增API | NA | 类名：global； API声明： export default class CallerInfoQueryExtensionContext 差异内容： export default class CallerInfoQueryExtensionContext | api/@hms.telephony.CallerInfoQueryExtensionContext.d.ts |
