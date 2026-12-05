---
title: "Scenario Fusion Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-scenariofusionkit-6011
fileName: js-apidiff-scenariofusionkit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# Scenario Fusion Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: atomicService; API declaration: enum FollowResult Difference: enum FollowResult | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: FollowResult; API declaration: SUCCESS = 0 Difference: SUCCESS = 0 | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: FollowResult; API declaration: FAILED = 1 Difference: FAILED = 1 | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: atomicService; API declaration: interface FollowComponentParams Difference: interface FollowComponentParams | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: FollowComponentParams; API declaration: pubId: string; Difference: pubId: string; | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: FollowComponentParams; API declaration: channelId?: string; Difference: channelId?: string; | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: FollowComponentParams; API declaration: offset?: Position \| Edges \| LocalizedEdges; Difference: offset?: Position \| Edges \| LocalizedEdges; | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: atomicService; API declaration: interface FollowCompleteResult Difference: interface FollowCompleteResult | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: FollowCompleteResult; API declaration: code: FollowResult; Difference: code: FollowResult; | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: atomicService; API declaration: interface FollowComponentCallback Difference: interface FollowComponentCallback | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: FollowComponentCallback; API declaration: onFollowComplete: AsyncCallback<FollowCompleteResult>; Difference: onFollowComplete: AsyncCallback<FollowCompleteResult>; | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
| API added | NA | Class Name: atomicService; API declaration: function showFollowComponent(ctx: UIContext, params: FollowComponentParams, callback: FollowComponentCallback): Promise<void>; Difference: function showFollowComponent(ctx: UIContext, params: FollowComponentParams, callback: FollowComponentCallback): Promise<void>; | api/@hms.core.atomicserviceComponent.atomicservice.d.ets |
