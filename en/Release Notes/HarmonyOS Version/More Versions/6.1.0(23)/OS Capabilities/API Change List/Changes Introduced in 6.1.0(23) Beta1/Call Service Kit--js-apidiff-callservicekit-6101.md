---
title: "Call Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-callservicekit-6101
fileName: js-apidiff-callservicekit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:11"
---
# Call Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace numberIdentify Difference: declare namespace numberIdentify | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: numberIdentify; API declaration: function isSupportEnterpriseNumberIdentify(context: Context): Promise<boolean>; Difference: function isSupportEnterpriseNumberIdentify(context: Context): Promise<boolean>; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: numberIdentify; API declaration: function queryNumberIdentifySwitchState(context: Context): SwitchState; Difference: function queryNumberIdentifySwitchState(context: Context): SwitchState; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: numberIdentify; API declaration: interface SwitchState Difference: interface SwitchState | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: SwitchState; API declaration: isNumberIdentifyEnabled: boolean; Difference: isNumberIdentifyEnabled: boolean; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: SwitchState; API declaration: isApplicationNumberIdentifyEnabled: boolean; Difference: isApplicationNumberIdentifyEnabled: boolean; | api/@hms.telephony.numberIdentify.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.telephony.numberIdentify.d.ts Difference: CallServiceKit | api/@hms.telephony.numberIdentify.d.ts |
