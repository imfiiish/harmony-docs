---
title: "Call Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-callservicekit-6002
fileName: js-apidiff-callservicekit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:19"
---
# Call Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| syscap变更 | 类名：global； API声明：export interface CallerInfo 差异内容：SystemCapability.Telephony.CallManager | 类名：global； API声明：export interface CallerInfo 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：CallerInfo； API声明：contactName: string; 差异内容：SystemCapability.Telephony.CallManager | 类名：CallerInfo； API声明：contactName: string; 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：CallerInfo； API声明：employeeId?: string; 差异内容：SystemCapability.Telephony.CallManager | 类名：CallerInfo； API声明：employeeId?: string; 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：CallerInfo； API声明：department?: string; 差异内容：SystemCapability.Telephony.CallManager | 类名：CallerInfo； API声明：department?: string; 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：CallerInfo； API声明：position?: string; 差异内容：SystemCapability.Telephony.CallManager | 类名：CallerInfo； API声明：position?: string; 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：global； API声明：export default class CallerInfoQueryExtensionAbility 差异内容：SystemCapability.Telephony.CallManager | 类名：global； API声明：export default class CallerInfoQueryExtensionAbility 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：CallerInfoQueryExtensionAbility； API声明：context: CallerInfoQueryExtensionContext; 差异内容：SystemCapability.Telephony.CallManager | 类名：CallerInfoQueryExtensionAbility； API声明：context: CallerInfoQueryExtensionContext; 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：CallerInfoQueryExtensionAbility； API声明：onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo>; 差异内容：SystemCapability.Telephony.CallManager | 类名：CallerInfoQueryExtensionAbility； API声明：onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo>; 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| syscap变更 | 类名：global； API声明：export default class CallerInfoQueryExtensionContext 差异内容：SystemCapability.Telephony.CallManager | 类名：global； API声明：export default class CallerInfoQueryExtensionContext 差异内容：SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionContext.d.ts |
