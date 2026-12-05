---
title: "Speech Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-speechkit-6111
fileName: js-apidiff-speechkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:13"
---
# Speech Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: AICaptionOptions; API declaration: onError: ErrorCallback; Difference: NA | Class Name: AICaptionOptions; API declaration: onError: ErrorCallback; Difference: 1012900013 | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: global; API declaration: export declare enum AICaptionFontSize Difference: export declare enum AICaptionFontSize | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionFontSize; API declaration: SMALL = 1 Difference: SMALL = 1 | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionFontSize; API declaration: NORMAL = 2 Difference: NORMAL = 2 | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionFontSize; API declaration: BIG = 3 Difference: BIG = 3 | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionFontSize; API declaration: LARGE = 4 Difference: LARGE = 4 | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionOptions; API declaration: sourceLanguage?: string; Difference: sourceLanguage?: string; | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionOptions; API declaration: targetLanguage?: string; Difference: targetLanguage?: string; | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionOptions; API declaration: fontSize?: AICaptionFontSize; Difference: fontSize?: AICaptionFontSize; | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: AICaptionOptions; API declaration: fontColor?: ResourceColor; Difference: fontColor?: ResourceColor; | api/@hms.ai.AICaption.d.ets |
| API added | NA | Class Name: global; API declaration: export type UpReadState = (readState: ReadStateCode) => void; Difference: export type UpReadState = (readState: ReadStateCode) => void; | api/@hms.ai.textReader.d.ets |
| API added | NA | Class Name: global; API declaration: export struct TextReaderIconV2 Difference: export struct TextReaderIconV2 | api/@hms.ai.textReader.d.ets |
| API added | NA | Class Name: TextReaderIconV2; API declaration: @Param readState: ReadStateCode; Difference: @Param readState: ReadStateCode; | api/@hms.ai.textReader.d.ets |
| API added | NA | Class Name: TextReaderIconV2; API declaration: @Event upReadState: UpReadState; Difference: @Event upReadState: UpReadState; | api/@hms.ai.textReader.d.ets |
| API added | NA | Class Name: TextReaderIconV2; API declaration: build(): void; Difference: build(): void; | api/@hms.ai.textReader.d.ets |
