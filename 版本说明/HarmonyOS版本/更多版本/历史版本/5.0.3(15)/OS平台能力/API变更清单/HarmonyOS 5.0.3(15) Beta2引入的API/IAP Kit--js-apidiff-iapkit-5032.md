---
title: "IAP Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-iapkit-5032
fileName: js-apidiff-iapkit-5032
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.3(15) > OS平台能力 > API变更清单 > HarmonyOS 5.0.3(15) Beta2引入的API"
updated: "2026-11-30 09:44:37"
---
# IAP Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：PurchaseParameter； API声明：quantity?: number; 差异内容：quantity?: number; | api/@hms.core.iap.d.ts |
| 新增API | NA | 类名：iap； API声明：function createRefundRequest(context: common.Context, purchaseOrderId: string): Promise<void>; 差异内容：function createRefundRequest(context: common.Context, purchaseOrderId: string): Promise<void>; | api/@hms.core.iap.d.ts |
| 新增API | NA | 类名：IAPErrorCode； API声明：PURCHASE_ALREADY_REFUNDED = 1001860061 差异内容：PURCHASE_ALREADY_REFUNDED = 1001860061 | api/@hms.core.iap.d.ts |
| 新增API | NA | 类名：IAPErrorCode； API声明：REFUND_NOT_ALLOWED = 1001860062 差异内容：REFUND_NOT_ALLOWED = 1001860062 | api/@hms.core.iap.d.ts |
