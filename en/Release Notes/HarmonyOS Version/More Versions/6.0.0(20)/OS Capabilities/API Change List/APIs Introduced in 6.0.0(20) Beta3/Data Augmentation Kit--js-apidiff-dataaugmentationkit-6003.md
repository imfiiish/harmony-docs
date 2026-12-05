---
title: "Data Augmentation Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-dataaugmentationkit-6003
fileName: js-apidiff-dataaugmentationkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Data Augmentation Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace localChatModel Difference: declare namespace localChatModel | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: localChatModel; API declaration: interface Config Difference: interface Config | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: Config; API declaration: isStream: boolean; Difference: isStream: boolean; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: localChatModel; API declaration: interface QuestionInfo Difference: interface QuestionInfo | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: QuestionInfo; API declaration: questionId: number; Difference: questionId: number; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: QuestionInfo; API declaration: content: string; Difference: content: string; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: localChatModel; API declaration: interface Answer Difference: interface Answer | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: Answer; API declaration: questionId: number; Difference: questionId: number; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: Answer; API declaration: content: string; Difference: content: string; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: Answer; API declaration: isFinished: boolean; Difference: isFinished: boolean; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: localChatModel; API declaration: function init(): Promise<boolean>; Difference: function init(): Promise<boolean>; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: localChatModel; API declaration: function chat(info: QuestionInfo, config: Config, callback: AsyncCallback<Answer>): Promise<void>; Difference: function chat(info: QuestionInfo, config: Config, callback: AsyncCallback<Answer>): Promise<void>; | api/@hms.data.localChatModel.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface ExplanationConfig Difference: interface ExplanationConfig | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ExplanationConfig; API declaration: groundTruths: Array<string>; Difference: groundTruths: Array<string>; | api/@hms.data.retrieval.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.data.localChatModel.d.ts Difference: DataAugmentationKit | api/@hms.data.localChatModel.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: ChatLLM; API declaration: abstract cancel(chatId: number): void; Difference: abstract cancel(chatId: number): void; | api/@hms.data.rag.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: RagSession; API declaration: cancel(runId: number): Promise<void>; Difference: cancel(runId: number): Promise<void>; | api/@hms.data.rag.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: RetrievalCondition; API declaration: explanation?: ExplanationConfig; Difference: explanation?: ExplanationConfig; | api/@hms.data.retrieval.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: RdbRecords; API declaration: missedGroundTruths?: Array<ItemInfo>; Difference: missedGroundTruths?: Array<ItemInfo>; | api/@hms.data.retrieval.d.ts |
