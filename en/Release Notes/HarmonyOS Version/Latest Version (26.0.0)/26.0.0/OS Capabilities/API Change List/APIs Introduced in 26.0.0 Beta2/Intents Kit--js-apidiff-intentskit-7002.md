---
title: "Intents Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-intentskit-7002
fileName: js-apidiff-intentskit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Intents Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：insightIntent； API declaration：function shareIntent(context: common.BaseContext, intents: InsightIntent[], callback: AsyncCallback<void>): void; Difference：NA | Class Name：insightIntent； API declaration：function shareIntent(context: common.BaseContext, intents: InsightIntent[], callback: AsyncCallback<void>): void; Difference：1000101102,1000101103 | api/@hms.ai.insightIntent.d.ts |
| Error code added | Class Name：insightIntent； API declaration：function shareIntent(context: common.BaseContext, intents: InsightIntent[]): Promise<void>; Difference：NA | Class Name：insightIntent； API declaration：function shareIntent(context: common.BaseContext, intents: InsightIntent[]): Promise<void>; Difference：1000101102,1000101103 | api/@hms.ai.insightIntent.d.ts |
| Error code added | Class Name：insightIntent； API declaration：function getSid(context: common.BaseContext, renew: boolean): Promise<string>; Difference：NA | Class Name：insightIntent； API declaration：function getSid(context: common.BaseContext, renew: boolean): Promise<string>; Difference：1000101103 | api/@hms.ai.insightIntent.d.ts |
