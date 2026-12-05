---
title: "UI Design Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-uidesignkit-6021
fileName: js-apidiff-uidesignkit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# UI Design Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Widget permission changed | Class Name: global; API declaration: export declare enum HdsSceneType Difference: NA | Class Name: global; API declaration: export declare enum HdsSceneType Difference: form | api/@hms.hds.HdsVisualComponent.d.ets |
| Widget permission changed | Class Name: global; API declaration: declare type HdsSceneFinishCallback = () => void; Difference: NA | Class Name: global; API declaration: declare type HdsSceneFinishCallback = () => void; Difference: form | api/@hms.hds.HdsVisualComponent.d.ets |
| Widget permission changed | Class Name: global; API declaration: export class HdsSceneController Difference: NA | Class Name: global; API declaration: export class HdsSceneController Difference: form | api/@hms.hds.HdsVisualComponent.d.ets |
| Widget permission changed | Class Name: global; API declaration: export declare class HdsVisualComponentAttribute Difference: NA | Class Name: global; API declaration: export declare class HdsVisualComponentAttribute Difference: form | api/@hms.hds.HdsVisualComponent.d.ets |
| Widget permission changed | Class Name: HdsVisualComponentAttribute; API declaration: scene(sceneType: HdsSceneType, controller: HdsSceneController, callback?: HdsSceneFinishCallback, frameRateRange?: hdsEffect.ExpectedFrameRateRange): HdsVisualComponentAttribute; Difference: NA | Class Name: HdsVisualComponentAttribute; API declaration: scene(sceneType: HdsSceneType, controller: HdsSceneController, callback?: HdsSceneFinishCallback, frameRateRange?: hdsEffect.ExpectedFrameRateRange): HdsVisualComponentAttribute; Difference: form | api/@hms.hds.HdsVisualComponent.d.ets |
| Widget permission changed | Class Name: global; API declaration: export declare const HdsVisualComponent: HdsVisualComponentInterface; Difference: NA | Class Name: global; API declaration: export declare const HdsVisualComponent: HdsVisualComponentInterface; Difference: form | api/@hms.hds.HdsVisualComponent.d.ets |
