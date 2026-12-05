---
title: "Account Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-accountkit-6101
fileName: js-apidiff-accountkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:09"
---
# Account Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: extendService; API declaration: function startAccountCenter(context: common.Context, callback: AsyncCallback<void>): void; Difference: NA | Class Name: extendService; API declaration: function startAccountCenter(context: common.Context, callback: AsyncCallback<void>): void; Difference: 1001600011 | api/@hms.core.account.extendservice.d.ts |
| Error code added | Class Name: extendService; API declaration: function startAccountCenter(context: common.Context): Promise<void>; Difference: NA | Class Name: extendService; API declaration: function startAccountCenter(context: common.Context): Promise<void>; Difference: 1001600011 | api/@hms.core.account.extendservice.d.ts |
| API added | NA | Class Name: ExtendErrorCode; API declaration: DEVICE_NOT_SUPPORTED = 1001600011 Difference: DEVICE_NOT_SUPPORTED = 1001600011 | api/@hms.core.account.extendservice.d.ts |
