---
title: "Payment Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-paymentkit-5051
fileName: js-apidiff-paymentkit-5051
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.5(17) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:18"
---
# Payment Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：paymentService； API声明：interface BindCardResult 差异内容：interface BindCardResult | api/@hms.core.payment.paymentService.d.ts |
| 新增API | NA | 类名：BindCardResult； API声明：hasBankCard: boolean; 差异内容：hasBankCard: boolean; | api/@hms.core.payment.paymentService.d.ts |
| 新增API | NA | 类名：BindCardResult； API声明：hasJustBoundCard?: boolean; 差异内容：hasJustBoundCard?: boolean; | api/@hms.core.payment.paymentService.d.ts |
| 新增API | NA | 类名：paymentService； API声明：function requestBindCard(context: common.UIAbilityContext \| common.UIExtensionContext): Promise<BindCardResult>; 差异内容：function requestBindCard(context: common.UIAbilityContext \| common.UIExtensionContext): Promise<BindCardResult>; | api/@hms.core.payment.paymentService.d.ts |
