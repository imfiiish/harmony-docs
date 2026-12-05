---
title: "Intents Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-intentskit-7002
fileName: js-apidiff-intentskit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:21"
---
# Intents Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：insightIntent； API声明：function shareIntent(context: common.BaseContext, intents: InsightIntent[], callback: AsyncCallback<void>): void; 差异内容：NA | 类名：insightIntent； API声明：function shareIntent(context: common.BaseContext, intents: InsightIntent[], callback: AsyncCallback<void>): void; 差异内容：1000101102,1000101103 | api/@hms.ai.insightIntent.d.ts |
| 新增错误码 | 类名：insightIntent； API声明：function shareIntent(context: common.BaseContext, intents: InsightIntent[]): Promise<void>; 差异内容：NA | 类名：insightIntent； API声明：function shareIntent(context: common.BaseContext, intents: InsightIntent[]): Promise<void>; 差异内容：1000101102,1000101103 | api/@hms.ai.insightIntent.d.ts |
| 新增错误码 | 类名：insightIntent； API声明：function getSid(context: common.BaseContext, renew: boolean): Promise<string>; 差异内容：NA | 类名：insightIntent； API声明：function getSid(context: common.BaseContext, renew: boolean): Promise<string>; 差异内容：1000101103 | api/@hms.ai.insightIntent.d.ts |
