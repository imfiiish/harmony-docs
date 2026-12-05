---
title: "Account Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-accountkit-510
fileName: js-apidiff-accountkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:09"
---
# Account Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: HuaweiIDProvider; API declaration: getMobileNumberConsistency(request: ConsistencyRequest): Promise<ConsistencyResult>; Difference: NA | Class Name: HuaweiIDProvider; API declaration: getMobileNumberConsistency(request: ConsistencyRequest): Promise<ConsistencyResult>; Difference: 801 | api/@hms.core.authentication.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LoginPanelParams; API declaration: riskLevel?: boolean; Difference: riskLevel?: boolean; | api/@hms.core.account.LoginComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LoginWithHuaweiIDButtonParams; API declaration: riskLevel?: boolean; Difference: riskLevel?: boolean; | api/@hms.core.account.LoginComponent.d.ets |
