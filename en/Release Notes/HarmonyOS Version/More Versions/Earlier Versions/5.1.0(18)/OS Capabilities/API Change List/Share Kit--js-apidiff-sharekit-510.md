---
title: "Share Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-sharekit-510
fileName: js-apidiff-sharekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Share Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: systemShare; API declaration: enum ShareAbilityName Difference: enum ShareAbilityName | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: COPY_TO_PASTEBOARD = 'SystemShare_CopyToPasteboard' Difference: COPY_TO_PASTEBOARD = 'SystemShare_CopyToPasteboard' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: SAVE_TO_MEDIA_ASSET = 'SystemShare_SaveToMediaAsset' Difference: SAVE_TO_MEDIA_ASSET = 'SystemShare_SaveToMediaAsset' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: SAVE_AS_FILE = 'SystemShare_SaveAsFile' Difference: SAVE_AS_FILE = 'SystemShare_SaveAsFile' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: PRINT = 'SystemShare_Print' Difference: PRINT = 'SystemShare_Print' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: SAVE_TO_SUPERHUB = 'SystemShare_Superhub' Difference: SAVE_TO_SUPERHUB = 'SystemShare_Superhub' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: COLLECTION = 'SystemShare_Collection' Difference: COLLECTION = 'SystemShare_Collection' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: HARMONYSHARE = 'SystemShare_HarmonyShare' Difference: HARMONYSHARE = 'SystemShare_HarmonyShare' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityName; API declaration: ENCRYPT = 'SystemShare_Encrypt' Difference: ENCRYPT = 'SystemShare_Encrypt' | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: systemShare; API declaration: interface ShareAbilityInfo Difference: interface ShareAbilityInfo | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareAbilityInfo; API declaration: name: string; Difference: name: string; | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: systemShare; API declaration: interface ShareOperationResult Difference: interface ShareOperationResult | api/@hms.collaboration.systemShare.d.ts |
| API added | NA | Class Name: ShareOperationResult; API declaration: targetAbilityInfo: ShareAbilityInfo; Difference: targetAbilityInfo: ShareAbilityInfo; | api/@hms.collaboration.systemShare.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: ShareController; API declaration: on(type: 'shareCompleted', callback: Callback<ShareOperationResult>): void; Difference: on(type: 'shareCompleted', callback: Callback<ShareOperationResult>): void; | api/@hms.collaboration.systemShare.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: ShareController; API declaration: off(type: 'shareCompleted', callback?: Callback<ShareOperationResult>): void; Difference: off(type: 'shareCompleted', callback?: Callback<ShareOperationResult>): void; | api/@hms.collaboration.systemShare.d.ts |
