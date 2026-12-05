---
title: "Payment Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-paymentkit-5111
fileName: js-apidiff-paymentkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Payment Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace realNameService Difference: declare namespace realNameService | api/@hms.core.payment.realNameService.d.ts |
| API added | NA | Class Name: realNameService; API declaration: function startRealNameVerification(context: common.UIAbilityContext \| common.UIExtensionContext, preVerifyId: string): Promise<string>; Difference: function startRealNameVerification(context: common.UIAbilityContext \| common.UIExtensionContext, preVerifyId: string): Promise<string>; | api/@hms.core.payment.realNameService.d.ts |
| API added | NA | Class Name: realNameService; API declaration: function startRealNameAuth(context: common.UIAbilityContext \| common.UIExtensionContext): Promise<string>; Difference: function startRealNameAuth(context: common.UIAbilityContext \| common.UIExtensionContext): Promise<string>; | api/@hms.core.payment.realNameService.d.ts |
| API added | NA | Class Name: realNameService; API declaration: function startFaceVerification(context: common.UIAbilityContext \| common.UIExtensionContext, preVerifyId: string): Promise<string>; Difference: function startFaceVerification(context: common.UIAbilityContext \| common.UIExtensionContext, preVerifyId: string): Promise<string>; | api/@hms.core.payment.realNameService.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.payment.realNameService.d.ts Difference: PaymentKit | api/@hms.core.payment.realNameService.d.ts |
