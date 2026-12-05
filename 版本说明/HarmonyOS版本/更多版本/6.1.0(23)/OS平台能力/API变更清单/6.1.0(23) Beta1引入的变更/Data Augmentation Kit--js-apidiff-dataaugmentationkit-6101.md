---
title: "Data Augmentation Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-dataaugmentationkit-6101
fileName: js-apidiff-dataaugmentationkit-6101
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.0(23) > OS平台能力 > API变更清单 > 6.1.0(23) Beta1引入的变更"
updated: "2026-11-30 09:44:20"
---
# Data Augmentation Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：knowledgeProcessor； API声明：interface KnowledgeProcessConfig 差异内容：interface KnowledgeProcessConfig | api/@hms.data.knowledgeProcessor.d.ts |
| 新增API | NA | 类名：KnowledgeProcessConfig； API声明：mode: KnowledgeProcessMode; 差异内容：mode: KnowledgeProcessMode; | api/@hms.data.knowledgeProcessor.d.ts |
| 新增API | NA | 类名：knowledgeProcessor； API声明：enum KnowledgeProcessMode 差异内容：enum KnowledgeProcessMode | api/@hms.data.knowledgeProcessor.d.ts |
| 新增API | NA | 类名：KnowledgeProcessMode； API声明：INVERTED_INDEX = 1 差异内容：INVERTED_INDEX = 1 | api/@hms.data.knowledgeProcessor.d.ts |
| 新增API | NA | 类名：KnowledgeProcessMode； API声明：INVERTED_INDEX_VECTORIZATION = 3 差异内容：INVERTED_INDEX_VECTORIZATION = 3 | api/@hms.data.knowledgeProcessor.d.ts |
| 新增API | NA | 类名：KnowledgeProcessor； API声明：startProcess(config: KnowledgeProcessConfig): Promise<void>; 差异内容：startProcess(config: KnowledgeProcessConfig): Promise<void>; | api/@hms.data.knowledgeProcessor.d.ts |
| 新增API | NA | 类名：KnowledgeProcessor； API声明：stopProcess(): Promise<void>; 差异内容：stopProcess(): Promise<void>; | api/@hms.data.knowledgeProcessor.d.ts |
| 新增API | NA | 类名：knowledgeProcessor； API声明：function cleanKnowledgeData(context: common.Context, config: KnowledgeProcessorConfig): Promise<void>; 差异内容：function cleanKnowledgeData(context: common.Context, config: KnowledgeProcessorConfig): Promise<void>; | api/@hms.data.knowledgeProcessor.d.ts |
