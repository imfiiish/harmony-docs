---
title: "IAP Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-iapkit-b031
fileName: js-apidiff-iapkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:38"
---
# IAP Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API模型切换 | 类名：iap； API声明： interface ConsumePurchaseParameter 差异内容：NA | 类名：iap； API声明： interface ConsumePurchaseParameter 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：ConsumePurchaseParameter； API声明：purchaseToken: string; 差异内容：NA | 类名：ConsumePurchaseParameter； API声明：purchaseToken: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：ConsumePurchaseParameter； API声明：developerChallenge?: string; 差异内容：NA | 类名：ConsumePurchaseParameter； API声明：developerChallenge?: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明： interface QueryPurchasesResult 差异内容：NA | 类名：iap； API声明： interface QueryPurchasesResult 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：QueryPurchasesResult； API声明：productList: string[]; 差异内容：NA | 类名：QueryPurchasesResult； API声明：productList: string[]; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：QueryPurchasesResult； API声明：inAppPurchaseDataList: string[]; 差异内容：NA | 类名：QueryPurchasesResult； API声明：inAppPurchaseDataList: string[]; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：QueryPurchasesResult； API声明：inAppSignatureList: string[]; 差异内容：NA | 类名：QueryPurchasesResult； API声明：inAppSignatureList: string[]; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：QueryPurchasesResult； API声明：continuationToken?: string; 差异内容：NA | 类名：QueryPurchasesResult； API声明：continuationToken?: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：QueryPurchasesResult； API声明：signatureAlgorithm: string; 差异内容：NA | 类名：QueryPurchasesResult； API声明：signatureAlgorithm: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：Product； API声明：price: string; 差异内容：NA | 类名：Product； API声明：price: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明： interface PurchaseResult 差异内容：NA | 类名：iap； API声明： interface PurchaseResult 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：PurchaseResult； API声明：inAppPurchaseData: string; 差异内容：NA | 类名：PurchaseResult； API声明：inAppPurchaseData: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：PurchaseResult； API声明：signature: string; 差异内容：NA | 类名：PurchaseResult； API声明：signature: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：PurchaseResult； API声明：signatureAlgorithm: string; 差异内容：NA | 类名：PurchaseResult； API声明：signatureAlgorithm: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明： interface ConsumeResult 差异内容：NA | 类名：iap； API声明： interface ConsumeResult 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：ConsumeResult； API声明：consumedPurchaseData: string; 差异内容：NA | 类名：ConsumeResult； API声明：consumedPurchaseData: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：ConsumeResult； API声明：signature: string; 差异内容：NA | 类名：ConsumeResult； API声明：signature: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：ConsumeResult； API声明：signatureAlgorithm: string; 差异内容：NA | 类名：ConsumeResult； API声明：signatureAlgorithm: string; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function queryEnvironmentStatus(context: common.Context, callback: AsyncCallback<void>): void; 差异内容：NA | 类名：iap； API声明：function queryEnvironmentStatus(context: common.Context, callback: AsyncCallback<void>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function queryProducts(context: common.UIAbilityContext, parameter: QueryProductsParameter, callback: AsyncCallback<Array<Product>>): void; 差异内容：NA | 类名：iap； API声明：function queryProducts(context: common.UIAbilityContext, parameter: QueryProductsParameter, callback: AsyncCallback<Array<Product>>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function purchase(context: common.UIAbilityContext, parameter: PurchaseParameter): Promise<PurchaseResult>; 差异内容：NA | 类名：iap； API声明：function purchase(context: common.UIAbilityContext, parameter: PurchaseParameter): Promise<PurchaseResult>; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function purchase(context: common.UIAbilityContext, parameter: PurchaseParameter, callback: AsyncCallback<PurchaseResult>): void; 差异内容：NA | 类名：iap； API声明：function purchase(context: common.UIAbilityContext, parameter: PurchaseParameter, callback: AsyncCallback<PurchaseResult>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function createPurchase(context: common.UIAbilityContext, parameter: PurchaseParameter, callback: AsyncCallback<CreatePurchaseResult>): void; 差异内容：NA | 类名：iap； API声明：function createPurchase(context: common.UIAbilityContext, parameter: PurchaseParameter, callback: AsyncCallback<CreatePurchaseResult>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function queryOwnedPurchases(context: common.UIAbilityContext, parameter: QueryPurchasesParameter): Promise<QueryPurchasesResult>; 差异内容：NA | 类名：iap； API声明：function queryOwnedPurchases(context: common.UIAbilityContext, parameter: QueryPurchasesParameter): Promise<QueryPurchasesResult>; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function queryOwnedPurchases(context: common.UIAbilityContext, parameter: QueryPurchasesParameter, callback: AsyncCallback<QueryPurchasesResult>): void; 差异内容：NA | 类名：iap； API声明：function queryOwnedPurchases(context: common.UIAbilityContext, parameter: QueryPurchasesParameter, callback: AsyncCallback<QueryPurchasesResult>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function consumePurchase(context: common.UIAbilityContext, parameter: ConsumePurchaseParameter): Promise<ConsumeResult>; 差异内容：NA | 类名：iap； API声明：function consumePurchase(context: common.UIAbilityContext, parameter: ConsumePurchaseParameter): Promise<ConsumeResult>; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function consumePurchase(context: common.UIAbilityContext, parameter: ConsumePurchaseParameter, callback: AsyncCallback<ConsumeResult>): void; 差异内容：NA | 类名：iap； API声明：function consumePurchase(context: common.UIAbilityContext, parameter: ConsumePurchaseParameter, callback: AsyncCallback<ConsumeResult>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function finishPurchase(context: common.UIAbilityContext, parameter: FinishPurchaseParameter, callback: AsyncCallback<void>): void; 差异内容：NA | 类名：iap； API声明：function finishPurchase(context: common.UIAbilityContext, parameter: FinishPurchaseParameter, callback: AsyncCallback<void>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function queryPurchaseRecords(context: common.UIAbilityContext, parameter: QueryPurchasesParameter): Promise<QueryPurchasesResult>; 差异内容：NA | 类名：iap； API声明：function queryPurchaseRecords(context: common.UIAbilityContext, parameter: QueryPurchasesParameter): Promise<QueryPurchasesResult>; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function queryPurchaseRecords(context: common.UIAbilityContext, parameter: QueryPurchasesParameter, callback: AsyncCallback<QueryPurchasesResult>): void; 差异内容：NA | 类名：iap； API声明：function queryPurchaseRecords(context: common.UIAbilityContext, parameter: QueryPurchasesParameter, callback: AsyncCallback<QueryPurchasesResult>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API模型切换 | 类名：iap； API声明：function queryPurchases(context: common.UIAbilityContext, parameter: QueryPurchasesParameter, callback: AsyncCallback<QueryPurchaseResult>): void; 差异内容：NA | 类名：iap； API声明：function queryPurchases(context: common.UIAbilityContext, parameter: QueryPurchasesParameter, callback: AsyncCallback<QueryPurchaseResult>): void; 差异内容：stagemodelonly | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：ConsumePurchaseParameter； API声明：purchaseToken: string; 差异内容：NA | 类名：ConsumePurchaseParameter； API声明：purchaseToken: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：ConsumePurchaseParameter； API声明：developerChallenge?: string; 差异内容：NA | 类名：ConsumePurchaseParameter； API声明：developerChallenge?: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：QueryPurchasesResult； API声明：productList: string[]; 差异内容：NA | 类名：QueryPurchasesResult； API声明：productList: string[]; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：QueryPurchasesResult； API声明：inAppPurchaseDataList: string[]; 差异内容：NA | 类名：QueryPurchasesResult； API声明：inAppPurchaseDataList: string[]; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：QueryPurchasesResult； API声明：inAppSignatureList: string[]; 差异内容：NA | 类名：QueryPurchasesResult； API声明：inAppSignatureList: string[]; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：QueryPurchasesResult； API声明：continuationToken?: string; 差异内容：NA | 类名：QueryPurchasesResult； API声明：continuationToken?: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：QueryPurchasesResult； API声明：signatureAlgorithm: string; 差异内容：NA | 类名：QueryPurchasesResult； API声明：signatureAlgorithm: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：PurchaseResult； API声明：inAppPurchaseData: string; 差异内容：NA | 类名：PurchaseResult； API声明：inAppPurchaseData: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：PurchaseResult； API声明：signature: string; 差异内容：NA | 类名：PurchaseResult； API声明：signature: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：PurchaseResult； API声明：signatureAlgorithm: string; 差异内容：NA | 类名：PurchaseResult； API声明：signatureAlgorithm: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：ConsumeResult； API声明：consumedPurchaseData: string; 差异内容：NA | 类名：ConsumeResult； API声明：consumedPurchaseData: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：ConsumeResult； API声明：signature: string; 差异内容：NA | 类名：ConsumeResult； API声明：signature: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| API废弃版本变更 | 类名：ConsumeResult； API声明：signatureAlgorithm: string; 差异内容：NA | 类名：ConsumeResult； API声明：signatureAlgorithm: string; 差异内容：4.1.0(11) | api/@hms.core.iap.d.ts |
| 错误码变更 | 类名：iap； API声明：function queryEnvironmentStatus(context: common.Context): Promise<void>; 差异内容：1001860000,1001860001,1001860004,1001860005,1001860050,1001860054,401 | 类名：iap； API声明：function queryEnvironmentStatus(context: common.Context): Promise<void>; 差异内容：1001860000,1001860001,1001860002,1001860004,1001860005,1001860050,1001860054,401 | api/@hms.core.iap.d.ts |
| 错误码变更 | 类名：iap； API声明：function showManagedSubscriptions(context: common.Context, uiParameter: UIWindowParameter, groupId?: string): Promise<void>; 差异内容：1001860001,1001860004,1001860005,1001860050,1001860054,401 | 类名：iap； API声明：function showManagedSubscriptions(context: common.Context, uiParameter: UIWindowParameter, groupId?: string): Promise<void>; 差异内容：1001860001,1001860002,1001860004,1001860005,1001860050,1001860054,401 | api/@hms.core.iap.d.ts |
