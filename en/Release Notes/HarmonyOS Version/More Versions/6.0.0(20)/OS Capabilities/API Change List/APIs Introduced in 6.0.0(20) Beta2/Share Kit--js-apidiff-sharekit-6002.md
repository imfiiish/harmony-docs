---
title: "Share Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-sharekit-6002
fileName: js-apidiff-sharekit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:13"
---
# Share Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: harmonyShare; API declaration: interface RecvCapability Difference: interface RecvCapability | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: RecvCapability; API declaration: utd: string; Difference: utd: string; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: RecvCapability; API declaration: maxSupportedCount: number; Difference: maxSupportedCount: number; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: function on(event: 'gesturesShare', callback: Callback<SharableTarget>): void; Difference: function on(event: 'gesturesShare', callback: Callback<SharableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
| API added | NA | Class Name: harmonyShare; API declaration: function off(event: 'gesturesShare', callback?: Callback<SharableTarget>): void; Difference: function off(event: 'gesturesShare', callback?: Callback<SharableTarget>): void; | api/@hms.collaboration.harmonyShare.d.ts |
| Mandatory property added to an API | Class Name: global; API declaration: Difference: NA | Class Name: RecvCapabilityRegistry; API declaration: capabilities: RecvCapability[]; Difference: capabilities: RecvCapability[]; | api/@hms.collaboration.harmonyShare.d.ts |
