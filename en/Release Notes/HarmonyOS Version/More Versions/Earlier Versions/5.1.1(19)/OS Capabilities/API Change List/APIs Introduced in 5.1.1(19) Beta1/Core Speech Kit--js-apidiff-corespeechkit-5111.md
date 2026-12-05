---
title: "Core Speech Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corespeechkit-5111
fileName: js-apidiff-corespeechkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Core Speech Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: textToSpeech; API declaration: function listVoices(queryParams: VoiceQuery): Promise<VoiceInfo[]>; Difference: function listVoices(queryParams: VoiceQuery): Promise<VoiceInfo[]>; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: textToSpeech; API declaration: function downloadVoice(downloadParams: VoiceDownload, callback: AsyncCallback<DownloadResponse>): void; Difference: function downloadVoice(downloadParams: VoiceDownload, callback: AsyncCallback<DownloadResponse>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: textToSpeech; API declaration: type OnDataCallback = (requestId: string, audio: ArrayBuffer, response: SynthesisResponse) => void; Difference: type OnDataCallback = (requestId: string, audio: ArrayBuffer, response: SynthesisResponse) => void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: textToSpeech; API declaration: export interface VoiceDownload Difference: export interface VoiceDownload | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: VoiceDownload; API declaration: requestId: string; Difference: requestId: string; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: VoiceDownload; API declaration: language: string; Difference: language: string; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: VoiceDownload; API declaration: person: number; Difference: person: number; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: VoiceDownload; API declaration: style: string; Difference: style: string; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: textToSpeech; API declaration: export interface DownloadResponse Difference: export interface DownloadResponse | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: requestId: string; Difference: requestId: string; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: on(type: 'start', callback: Callback<string>): void; Difference: on(type: 'start', callback: Callback<string>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: off(type: 'start', callback?: Callback<string>): void; Difference: off(type: 'start', callback?: Callback<string>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: on(type: 'progress', callback: Callback<string>): void; Difference: on(type: 'progress', callback: Callback<string>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: off(type: 'progress', callback?: Callback<string>): void; Difference: off(type: 'progress', callback?: Callback<string>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: on(type: 'complete', callback: Callback<VoiceInfo>): void; Difference: on(type: 'complete', callback: Callback<VoiceInfo>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: off(type: 'complete', callback?: Callback<VoiceInfo>): void; Difference: off(type: 'complete', callback?: Callback<VoiceInfo>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: on(type: 'cancel', callback: Callback<string>): void; Difference: on(type: 'cancel', callback: Callback<string>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: off(type: 'cancel', callback?: Callback<string>): void; Difference: off(type: 'cancel', callback?: Callback<string>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: on(type: 'error', callback: ErrorCallback<BusinessError>): void; Difference: on(type: 'error', callback: ErrorCallback<BusinessError>): void; | api/@hms.ai.textToSpeech.d.ts |
| API added | NA | Class Name: DownloadResponse; API declaration: off(type: 'error', callback?: ErrorCallback<BusinessError>): void; Difference: off(type: 'error', callback?: ErrorCallback<BusinessError>): void; | api/@hms.ai.textToSpeech.d.ts |
| Function changed | Class Name: SpeakListener; API declaration: onData?: (requestId: string, audio: ArrayBuffer, response: SynthesisResponse) => void; Difference: (requestId: string, audio: ArrayBuffer, response: SynthesisResponse) => void | Class Name: SpeakListener; API declaration: onData?: OnDataCallback; Difference: OnDataCallback | api/@hms.ai.textToSpeech.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: VoiceInfo; API declaration: status?: string; Difference: status?: string; | api/@hms.ai.textToSpeech.d.ts |
