---
title: "Natural Language Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-naturallanguagekit-b060
fileName: js-apidiff-naturallanguagekit-b060
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta5引入的API"
updated: "2026-11-30 09:44:37"
---
# Natural Language Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：textProcessing； API声明：function init(): Promise<boolean>; 差异内容：1011200001,1011200002,200,401 | 类名：textProcessing； API声明：function init(): Promise<boolean>; 差异内容：1011200001,1011200002 | api/@hms.ai.nlp.textProcessing.d.ts |
| 错误码变更 | 类名：textProcessing； API声明：function release(): Promise<boolean>; 差异内容：1011200001,1011200002,200,401 | 类名：textProcessing； API声明：function release(): Promise<boolean>; 差异内容：1011200001,1011200002 | api/@hms.ai.nlp.textProcessing.d.ts |
| 错误码变更 | 类名：textProcessing； API声明：function getWordSegment(text: string): Promise<Array<WordSegment>>; 差异内容：1011200001,1011200002,200,401 | 类名：textProcessing； API声明：function getWordSegment(text: string): Promise<Array<WordSegment>>; 差异内容：1011200001,1011200002,401 | api/@hms.ai.nlp.textProcessing.d.ts |
| 错误码变更 | 类名：textProcessing； API声明：function getEntity(text: string, entityConfig?: EntityConfig): Promise<Array<Entity>>; 差异内容：1011200001,1011200002,200,401 | 类名：textProcessing； API声明：function getEntity(text: string, entityConfig?: EntityConfig): Promise<Array<Entity>>; 差异内容：1011200001,1011200002,401 | api/@hms.ai.nlp.textProcessing.d.ts |
