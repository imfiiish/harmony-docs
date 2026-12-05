---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-7001
fileName: js-apidiff-screentimeguardkit-7001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta1引入的API"
updated: "2026-11-30 09:44:21"
---
# Screen Time Guard Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：GuardServiceErrorCode； API声明：SYSCAP_UNSUPPORTED_STRATEGY_TYPE = 1019000011 差异内容：SYSCAP_UNSUPPORTED_STRATEGY_TYPE = 1019000011 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| 新增API | NA | 类名：guardService； API声明：interface GuardStrategyData 差异内容：interface GuardStrategyData | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| 新增API | NA | 类名：GuardStrategyData； API声明：usageDuration: number; 差异内容：usageDuration: number; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| 新增API | NA | 类名：guardService； API声明：function queryGuardStrategyData(strategyName: string): Promise<GuardStrategyData>; 差异内容：function queryGuardStrategyData(strategyName: string): Promise<GuardStrategyData>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
