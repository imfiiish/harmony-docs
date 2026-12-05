---
title: "Live View Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-liveviewkit-7002
fileName: js-apidiff-liveviewkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Live View Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：liveViewManager； API declaration：function startLiveView(liveView: LiveView): Promise<LiveViewResult>; Difference：NA | Class Name：liveViewManager； API declaration：function startLiveView(liveView: LiveView): Promise<LiveViewResult>; Difference：1003500021 | api/@hms.core.liveview.liveViewManager.d.ts |
| Error code added | Class Name：liveViewManager； API declaration：function updateLiveView(liveView: LiveView): Promise<LiveViewResult>; Difference：NA | Class Name：liveViewManager； API declaration：function updateLiveView(liveView: LiveView): Promise<LiveViewResult>; Difference：1003500021 | api/@hms.core.liveview.liveViewManager.d.ts |
| Error code added | Class Name：liveViewManager； API declaration：function stopLiveView(liveView: LiveView): Promise<LiveViewResult>; Difference：NA | Class Name：liveViewManager； API declaration：function stopLiveView(liveView: LiveView): Promise<LiveViewResult>; Difference：1003500021 | api/@hms.core.liveview.liveViewManager.d.ts |
| Error code added | Class Name：liveViewManager； API declaration：function startLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; Difference：NA | Class Name：liveViewManager； API declaration：function startLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; Difference：1003500021 | api/@hms.core.liveview.liveViewManager.d.ts |
| Error code added | Class Name：liveViewManager； API declaration：function stopLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; Difference：NA | Class Name：liveViewManager； API declaration：function stopLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; Difference：1003500021 | api/@hms.core.liveview.liveViewManager.d.ts |
| Property changed | Class Name：PrimaryData； API declaration：layoutData?: ProgressLayout \| PickupLayout \| FlightLayout \| ScoreLayout \| NavigationLayout; Difference：ProgressLayout,PickupLayout,FlightLayout,ScoreLayout,NavigationLayout | Class Name：PrimaryData； API declaration：layoutData?: ProgressLayout \| PickupLayout \| FlightLayout \| ScoreLayout \| NavigationLayout \| CustomLayout; Difference：ProgressLayout,PickupLayout,FlightLayout,ScoreLayout,NavigationLayout,CustomLayout | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name：global； API declaration：export interface CardInfo Difference：export interface CardInfo | api/@hms.core.liveview.LiveViewCardExtensionAbility.d.ts |
| API added | NA | Class Name：CardInfo； API declaration：pagePath: string; Difference：pagePath: string; | api/@hms.core.liveview.LiveViewCardExtensionAbility.d.ts |
| API added | NA | Class Name：CardInfo； API declaration：storage?: LocalStorage; Difference：storage?: LocalStorage; | api/@hms.core.liveview.LiveViewCardExtensionAbility.d.ts |
| API added | NA | Class Name：global； API declaration：export default class LiveViewCardExtensionAbility Difference：export default class LiveViewCardExtensionAbility | api/@hms.core.liveview.LiveViewCardExtensionAbility.d.ts |
| API added | NA | Class Name：LiveViewCardExtensionAbility； API declaration：public context: LiveViewCardExtensionContext; Difference：public context: LiveViewCardExtensionContext; | api/@hms.core.liveview.LiveViewCardExtensionAbility.d.ts |
| API added | NA | Class Name：LiveViewCardExtensionAbility； API declaration：public onRender(param: Record<string, string>): CardInfo; Difference：public onRender(param: Record<string, string>): CardInfo; | api/@hms.core.liveview.LiveViewCardExtensionAbility.d.ts |
| API added | NA | Class Name：global； API declaration：export default class LiveViewCardExtensionContext Difference：export default class LiveViewCardExtensionContext | api/@hms.core.liveview.LiveViewCardExtensionContext.d.ts |
| API added | NA | Class Name：LiveView； API declaration：shareUrl?: string; Difference：shareUrl?: string; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name：LayoutType； API declaration：LAYOUT_TYPE_CUSTOM = 100 Difference：LAYOUT_TYPE_CUSTOM = 100 | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name：liveViewManager； API declaration：export interface CustomLayout Difference：export interface CustomLayout | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name：CustomLayout； API declaration：abilityName: string; Difference：abilityName: string; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name：CustomLayout； API declaration：abilityParameters?: Record<string, string>; Difference：abilityParameters?: Record<string, string>; | api/@hms.core.liveview.liveViewManager.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.core.liveview.LiveViewCardExtensionAbility.d.ts Difference：LiveViewKit | api/@hms.core.liveview.LiveViewCardExtensionAbility.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.core.liveview.LiveViewCardExtensionContext.d.ts Difference：LiveViewKit | api/@hms.core.liveview.LiveViewCardExtensionContext.d.ts |
