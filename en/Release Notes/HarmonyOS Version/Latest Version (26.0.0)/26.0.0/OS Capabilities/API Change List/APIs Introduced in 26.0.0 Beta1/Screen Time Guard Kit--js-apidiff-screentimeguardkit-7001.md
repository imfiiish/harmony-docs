---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-7001
fileName: js-apidiff-screentimeguardkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Screen Time Guard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：GuardServiceErrorCode； API declaration：SYSCAP_UNSUPPORTED_STRATEGY_TYPE = 1019000011 Difference：SYSCAP_UNSUPPORTED_STRATEGY_TYPE = 1019000011 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name：guardService； API declaration：interface GuardStrategyData Difference：interface GuardStrategyData | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name：GuardStrategyData； API declaration：usageDuration: number; Difference：usageDuration: number; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name：guardService； API declaration：function queryGuardStrategyData(strategyName: string): Promise<GuardStrategyData>; Difference：function queryGuardStrategyData(strategyName: string): Promise<GuardStrategyData>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
