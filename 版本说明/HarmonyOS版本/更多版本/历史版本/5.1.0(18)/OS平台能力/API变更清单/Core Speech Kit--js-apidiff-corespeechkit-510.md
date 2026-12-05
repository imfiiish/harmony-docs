---
title: "Core Speech Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-corespeechkit-510
fileName: js-apidiff-corespeechkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:19"
---
# Core Speech Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：speechRecognizer； API声明：function createEngine(createEngineParams: CreateEngineParams, callback: AsyncCallback<SpeechRecognitionEngine>): void; 差异内容：NA | 类名：speechRecognizer； API声明：function createEngine(createEngineParams: CreateEngineParams, callback: AsyncCallback<SpeechRecognitionEngine>): void; 差异内容：1002200009 | api/@hms.ai.speechRecognizer.d.ts |
| 新增错误码 | 类名：speechRecognizer； API声明：function createEngine(createEngineParams: CreateEngineParams): Promise<SpeechRecognitionEngine>; 差异内容：NA | 类名：speechRecognizer； API声明：function createEngine(createEngineParams: CreateEngineParams): Promise<SpeechRecognitionEngine>; 差异内容：1002200009 | api/@hms.ai.speechRecognizer.d.ts |
| 新增错误码 | 类名：SpeechRecognitionEngine； API声明：listLanguages(params: LanguageQuery, callback: AsyncCallback<Array<string>>): void; 差异内容：NA | 类名：SpeechRecognitionEngine； API声明：listLanguages(params: LanguageQuery, callback: AsyncCallback<Array<string>>): void; 差异内容：1002200009 | api/@hms.ai.speechRecognizer.d.ts |
| 新增错误码 | 类名：SpeechRecognitionEngine； API声明：listLanguages(params: LanguageQuery): Promise<Array<string>>; 差异内容：NA | 类名：SpeechRecognitionEngine； API声明：listLanguages(params: LanguageQuery): Promise<Array<string>>; 差异内容：1002200009 | api/@hms.ai.speechRecognizer.d.ts |
