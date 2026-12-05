---
title: "Payment Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-paymentkit-b105
fileName: js-apidiff-paymentkit-b105
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.1(13) > OS平台能力 > API变更清单 > HarmonyOS 5.0.1(13) Beta3引入的API"
updated: "2026-11-30 09:44:38"
---
# Payment Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明： declare namespace ecnyPaymentService 差异内容： declare namespace ecnyPaymentService | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：ecnyPaymentService； API声明：function requestEcnyPayment(context: common.Context, orderInfo: EcnyOrderInfo): Promise<EcnyPayResult>; 差异内容：function requestEcnyPayment(context: common.Context, orderInfo: EcnyOrderInfo): Promise<EcnyPayResult>; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：ecnyPaymentService； API声明： interface EcnyOrderInfo 差异内容： interface EcnyOrderInfo | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：merchantAppId: string; 差异内容：merchantAppId: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：merchantNo: string; 差异内容：merchantNo: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：acqAgtInstnId?: string; 差异内容：acqAgtInstnId?: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：creditorInstitutionId: string; 差异内容：creditorInstitutionId: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：encryptedKey: string; 差异内容：encryptedKey: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：encryptedInfo: string; 差异内容：encryptedInfo: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：encryptionSN?: string; 差异内容：encryptionSN?: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：lastWalletId?: string; 差异内容：lastWalletId?: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyOrderInfo； API声明：extraInfo?: string; 差异内容：extraInfo?: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：ecnyPaymentService； API声明： interface EcnyPayResult 差异内容： interface EcnyPayResult | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyPayResult； API声明：orderNo: string; 差异内容：orderNo: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
| 新增API | NA | 类名：EcnyPayResult； API声明：extraInfo?: string; 差异内容：extraInfo?: string; | api/@hms.core.payment.ecnyPaymentService.d.ts |
