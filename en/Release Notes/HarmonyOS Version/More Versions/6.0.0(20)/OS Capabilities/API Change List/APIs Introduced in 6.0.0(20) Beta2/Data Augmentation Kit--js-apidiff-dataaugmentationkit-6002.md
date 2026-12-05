---
title: "Data Augmentation Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-dataaugmentationkit-6002
fileName: js-apidiff-dataaugmentationkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:11"
---
# Data Augmentation Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: Retriever; API declaration: retrieveRdb(query: string, condition: RetrievalCondition): Promise<RdbRecords>; Difference: NA | Class Name: Retriever; API declaration: retrieveRdb(query: string, condition: RetrievalCondition): Promise<RdbRecords>; Difference: 1021200012 | api/@hms.data.retrieval.d.ts |
| Property changed | Class Name: VectorQuery; API declaration: value: Float32Array; Difference: value: Float32Array; | Class Name: VectorQuery; API declaration: value?: Float32Array; Difference: value?: Float32Array; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace knowledgeProcessor Difference: declare namespace knowledgeProcessor | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: knowledgeProcessor; API declaration: function getKnowledgeProcessor(context: common.BaseContext, config: KnowledgeProcessorConfig): Promise<KnowledgeProcessor>; Difference: function getKnowledgeProcessor(context: common.BaseContext, config: KnowledgeProcessorConfig): Promise<KnowledgeProcessor>; | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: knowledgeProcessor; API declaration: interface KnowledgeProcessorConfig Difference: interface KnowledgeProcessorConfig | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeProcessorConfig; API declaration: sourceConfig: KnowledgeSourceConfig; Difference: sourceConfig: KnowledgeSourceConfig; | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: knowledgeProcessor; API declaration: interface KnowledgeSourceConfig Difference: interface KnowledgeSourceConfig | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeSourceConfig; API declaration: rdbSource?: relationalStore.StoreConfig; Difference: rdbSource?: relationalStore.StoreConfig; | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: knowledgeProcessor; API declaration: enum ProcessorStatus Difference: enum ProcessorStatus | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: ProcessorStatus; API declaration: DATA_REMAINING_TO_PROCESS = 0 Difference: DATA_REMAINING_TO_PROCESS = 0 | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: ProcessorStatus; API declaration: DATA_PROCESSING_IN_PROGRESS = 1 Difference: DATA_PROCESSING_IN_PROGRESS = 1 | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: ProcessorStatus; API declaration: DATA_PROCESSING_COMPLETE = 2 Difference: DATA_PROCESSING_COMPLETE = 2 | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: knowledgeProcessor; API declaration: interface KnowledgeProcessor Difference: interface KnowledgeProcessor | api/@hms.data.knowledgeProcessor.d.ts |
| API added | NA | Class Name: KnowledgeProcessor; API declaration: getStatus(): Promise<ProcessorStatus>; Difference: getStatus(): Promise<ProcessorStatus>; | api/@hms.data.knowledgeProcessor.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.data.knowledgeProcessor.d.ts Difference: DataAugmentationKit | api/@hms.data.knowledgeProcessor.d.ts |
