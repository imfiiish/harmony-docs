---
title: "Account Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-accountkit-6003
fileName: js-apidiff-accountkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:09"
---
# Account Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API updated to support for atomic services | Class Name: AuthorizationWithHuaweiIDCredential; API declaration: readonly avatarUri?: string; Difference: NA | Class Name: AuthorizationWithHuaweiIDCredential; API declaration: readonly avatarUri?: string; Difference: atomicservice | api/@hms.core.authentication.d.ts |
| API updated to support for atomic services | Class Name: AuthorizationWithHuaweiIDCredential; API declaration: readonly nickName?: string; Difference: NA | Class Name: AuthorizationWithHuaweiIDCredential; API declaration: readonly nickName?: string; Difference: atomicservice | api/@hms.core.authentication.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LoginPanelParams; API declaration: securityVerification?: boolean; Difference: securityVerification?: boolean; | api/@hms.core.account.LoginComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HuaweiIDCredential; API declaration: readonly enableSecurityVerification?: boolean; Difference: readonly enableSecurityVerification?: boolean; | api/@hms.core.account.LoginComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LoginWithHuaweiIDButtonParams; API declaration: securityVerification?: boolean; Difference: securityVerification?: boolean; | api/@hms.core.account.LoginComponent.d.ets |
