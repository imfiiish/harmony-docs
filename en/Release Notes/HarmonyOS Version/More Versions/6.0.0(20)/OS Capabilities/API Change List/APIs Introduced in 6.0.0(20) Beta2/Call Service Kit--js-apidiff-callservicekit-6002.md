---
title: "Call Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-callservicekit-6002
fileName: js-apidiff-callservicekit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:11"
---
# Call Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Syscap Changed | Class Name: global; API declaration: export interface CallerInfo Difference: SystemCapability.Telephony.CallManager | Class Name: global; API declaration: export interface CallerInfo Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: CallerInfo; API declaration: contactName: string; Difference: SystemCapability.Telephony.CallManager | Class Name: CallerInfo; API declaration: contactName: string; Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: CallerInfo; API declaration: employeeId?: string; Difference: SystemCapability.Telephony.CallManager | Class Name: CallerInfo; API declaration: employeeId?: string; Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: CallerInfo; API declaration: department?: string; Difference: SystemCapability.Telephony.CallManager | Class Name: CallerInfo; API declaration: department?: string; Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: CallerInfo; API declaration: position?: string; Difference: SystemCapability.Telephony.CallManager | Class Name: CallerInfo; API declaration: position?: string; Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: global; API declaration: export default class CallerInfoQueryExtensionAbility Difference: SystemCapability.Telephony.CallManager | Class Name: global; API declaration: export default class CallerInfoQueryExtensionAbility Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: CallerInfoQueryExtensionAbility; API declaration: context: CallerInfoQueryExtensionContext; Difference: SystemCapability.Telephony.CallManager | Class Name: CallerInfoQueryExtensionAbility; API declaration: context: CallerInfoQueryExtensionContext; Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: CallerInfoQueryExtensionAbility; API declaration: onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo>; Difference: SystemCapability.Telephony.CallManager | Class Name: CallerInfoQueryExtensionAbility; API declaration: onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo>; Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| Syscap Changed | Class Name: global; API declaration: export default class CallerInfoQueryExtensionContext Difference: SystemCapability.Telephony.CallManager | Class Name: global; API declaration: export default class CallerInfoQueryExtensionContext Difference: SystemCapability.Telephony.NumberIdentifyService | api/@hms.telephony.CallerInfoQueryExtensionContext.d.ts |
