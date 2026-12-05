---
title: "Account Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-accountkit-510
fileName: js-apidiff-accountkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:16"
---
# Account Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：HuaweiIDProvider； API声明：getMobileNumberConsistency(request: ConsistencyRequest): Promise<ConsistencyResult>; 差异内容：NA | 类名：HuaweiIDProvider； API声明：getMobileNumberConsistency(request: ConsistencyRequest): Promise<ConsistencyResult>; 差异内容：801 | api/@hms.core.authentication.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：LoginPanelParams； API声明：riskLevel?: boolean; 差异内容：riskLevel?: boolean; | api/@hms.core.account.LoginComponent.d.ets |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：LoginWithHuaweiIDButtonParams； API声明：riskLevel?: boolean; 差异内容：riskLevel?: boolean; | api/@hms.core.account.LoginComponent.d.ets |
