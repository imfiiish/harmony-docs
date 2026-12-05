---
title: "Account Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-accountkit-6101
fileName: js-apidiff-accountkit-6101
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.0(23) > OS平台能力 > API变更清单 > 6.1.0(23) Beta1引入的变更"
updated: "2026-11-30 09:44:15"
---
# Account Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：extendService； API声明：function startAccountCenter(context: common.Context, callback: AsyncCallback<void>): void; 差异内容：NA | 类名：extendService； API声明：function startAccountCenter(context: common.Context, callback: AsyncCallback<void>): void; 差异内容：1001600011 | api/@hms.core.account.extendservice.d.ts |
| 新增错误码 | 类名：extendService； API声明：function startAccountCenter(context: common.Context): Promise<void>; 差异内容：NA | 类名：extendService； API声明：function startAccountCenter(context: common.Context): Promise<void>; 差异内容：1001600011 | api/@hms.core.account.extendservice.d.ts |
| 新增API | NA | 类名：ExtendErrorCode； API声明：DEVICE_NOT_SUPPORTED = 1001600011 差异内容：DEVICE_NOT_SUPPORTED = 1001600011 | api/@hms.core.account.extendservice.d.ts |
