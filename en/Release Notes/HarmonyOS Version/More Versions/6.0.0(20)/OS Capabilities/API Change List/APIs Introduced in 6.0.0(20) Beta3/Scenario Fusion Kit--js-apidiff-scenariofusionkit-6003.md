---
title: "Scenario Fusion Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-scenariofusionkit-6003
fileName: js-apidiff-scenariofusionkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Scenario Fusion Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: OpenType; API declaration: REQUEST_SUBSCRIBE_MESSAGE = 12 Difference: REQUEST_SUBSCRIBE_MESSAGE = 12 | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| API added | NA | Class Name: OpenType; API declaration: SHARE = 13 Difference: SHARE = 13 | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| API added | NA | Class Name: OpenType; API declaration: FEEDBACK = 14 Difference: FEEDBACK = 14 | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| API added | NA | Class Name: functionalButtonComponentManager; API declaration: export interface RequestSubscribeMessageResult Difference: export interface RequestSubscribeMessageResult | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| API added | NA | Class Name: RequestSubscribeMessageResult; API declaration: code: string; Difference: code: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| API added | NA | Class Name: functionalButtonComponentManager; API declaration: export interface ShareParam Difference: export interface ShareParam | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| API added | NA | Class Name: ShareParam; API declaration: description?: string; Difference: description?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| API added | NA | Class Name: ShareParam; API declaration: previewUri?: string; Difference: previewUri?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonController; API declaration: onRequestSubscribeMessage(callback: AsyncCallback<RequestSubscribeMessageResult>): FunctionalButtonController; Difference: onRequestSubscribeMessage(callback: AsyncCallback<RequestSubscribeMessageResult>): FunctionalButtonController; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonController; API declaration: onShare(callback: AsyncCallback<void>): FunctionalButtonController; Difference: onShare(callback: AsyncCallback<void>): FunctionalButtonController; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonController; API declaration: onFeedback(callback: AsyncCallback<void>): FunctionalButtonController; Difference: onFeedback(callback: AsyncCallback<void>): FunctionalButtonController; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonParams; API declaration: subSceneId?: string; Difference: subSceneId?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonParams; API declaration: shareParam?: ShareParam; Difference: shareParam?: ShareParam; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
