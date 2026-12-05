---
title: "Core Speech Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corespeechkit-510
fileName: js-apidiff-corespeechkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Core Speech Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: speechRecognizer; API declaration: function createEngine(createEngineParams: CreateEngineParams, callback: AsyncCallback<SpeechRecognitionEngine>): void; Difference: NA | Class Name: speechRecognizer; API declaration: function createEngine(createEngineParams: CreateEngineParams, callback: AsyncCallback<SpeechRecognitionEngine>): void; Difference: 1002200009 | api/@hms.ai.speechRecognizer.d.ts |
| Error code added | Class Name: speechRecognizer; API declaration: function createEngine(createEngineParams: CreateEngineParams): Promise<SpeechRecognitionEngine>; Difference: NA | Class Name: speechRecognizer; API declaration: function createEngine(createEngineParams: CreateEngineParams): Promise<SpeechRecognitionEngine>; Difference: 1002200009 | api/@hms.ai.speechRecognizer.d.ts |
| Error code added | Class Name: SpeechRecognitionEngine; API declaration: listLanguages(params: LanguageQuery, callback: AsyncCallback<Array<string>>): void; Difference: NA | Class Name: SpeechRecognitionEngine; API declaration: listLanguages(params: LanguageQuery, callback: AsyncCallback<Array<string>>): void; Difference: 1002200009 | api/@hms.ai.speechRecognizer.d.ts |
| Error code added | Class Name: SpeechRecognitionEngine; API declaration: listLanguages(params: LanguageQuery): Promise<Array<string>>; Difference: NA | Class Name: SpeechRecognitionEngine; API declaration: listLanguages(params: LanguageQuery): Promise<Array<string>>; Difference: 1002200009 | api/@hms.ai.speechRecognizer.d.ts |
