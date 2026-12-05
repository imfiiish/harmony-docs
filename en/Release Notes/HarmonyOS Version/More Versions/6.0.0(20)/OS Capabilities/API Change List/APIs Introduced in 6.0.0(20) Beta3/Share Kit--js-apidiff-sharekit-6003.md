---
title: "Share Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-sharekit-6003
fileName: js-apidiff-sharekit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Share Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: harmonyShare; API declaration: function on(event: 'gesturesShare', capability: SendCapabilityRegistry, callback: Callback<SharableTarget>): void; Difference: function on(event: 'gesturesShare', capability: SendCapabilityRegistry, callback: Callback<SharableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: function off(event: 'gesturesShare', capability: SendCapabilityRegistry, callback?: Callback<SharableTarget>): void; Difference: function off(event: 'gesturesShare', capability: SendCapabilityRegistry, callback?: Callback<SharableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: interface UpdatedData Difference: interface UpdatedData | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: UpdatedData; API declaration: thumbnailUri?: string; Difference: thumbnailUri?: string; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: enum ReceivableErrorCode Difference: enum ReceivableErrorCode | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: ReceivableErrorCode; API declaration: NO_RECEIVABLE_ERROR = 1 Difference: NO_RECEIVABLE_ERROR = 1 | api/@hms.collaboration.harmonyShare.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SharableTarget; API declaration: updateShareData(data: UpdatedData): Promise<void>; Difference: updateShareData(data: UpdatedData): Promise<void>; | api/@hms.collaboration.harmonyShare.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ReceivableTarget; API declaration: reject(error: ReceivableErrorCode): Promise<void>; Difference: reject(error: ReceivableErrorCode): Promise<void>; | api/@hms.collaboration.harmonyShare.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SendCapabilityRegistry; API declaration: sendOnly?: boolean; Difference: sendOnly?: boolean; | api/@hms.collaboration.harmonyShare.d.ts |
