---
title: "Data Augmentation Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-dataaugmentationkit-6101
fileName: js-apidiff-dataaugmentationkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# Data Augmentation Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: knowledgeProcessor; API declaration: interface KnowledgeProcessConfig Difference: interface KnowledgeProcessConfig | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeProcessConfig; API declaration: mode: KnowledgeProcessMode; Difference: mode: KnowledgeProcessMode; | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: knowledgeProcessor; API declaration: enum KnowledgeProcessMode Difference: enum KnowledgeProcessMode | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeProcessMode; API declaration: INVERTED_INDEX = 1 Difference: INVERTED_INDEX = 1 | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeProcessMode; API declaration: INVERTED_INDEX_VECTORIZATION = 3 Difference: INVERTED_INDEX_VECTORIZATION = 3 | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeProcessor; API declaration: startProcess(config: KnowledgeProcessConfig): Promise<void>; Difference: startProcess(config: KnowledgeProcessConfig): Promise<void>; | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeProcessor; API declaration: stopProcess(): Promise<void>; Difference: stopProcess(): Promise<void>; | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: knowledgeProcessor; API declaration: function cleanKnowledgeData(context: common.Context, config: KnowledgeProcessorConfig): Promise<void>; Difference: function cleanKnowledgeData(context: common.Context, config: KnowledgeProcessorConfig): Promise<void>; | api/@hms.data.knowledgeProcessor.d.ts |
