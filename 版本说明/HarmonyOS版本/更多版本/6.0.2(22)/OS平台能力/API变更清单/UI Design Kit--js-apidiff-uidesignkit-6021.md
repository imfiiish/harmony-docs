---
title: "UI Design Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-uidesignkit-6021
fileName: js-apidiff-uidesignkit-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# UI Design Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API卡片权限变更 | 类名：global； API声明：export declare enum HdsSceneType 差异内容：NA | 类名：global； API声明：export declare enum HdsSceneType 差异内容：form | api/@hms.hds.HdsVisualComponent.d.ets |
| API卡片权限变更 | 类名：global； API声明：declare type HdsSceneFinishCallback = () => void; 差异内容：NA | 类名：global； API声明：declare type HdsSceneFinishCallback = () => void; 差异内容：form | api/@hms.hds.HdsVisualComponent.d.ets |
| API卡片权限变更 | 类名：global； API声明：export class HdsSceneController 差异内容：NA | 类名：global； API声明：export class HdsSceneController 差异内容：form | api/@hms.hds.HdsVisualComponent.d.ets |
| API卡片权限变更 | 类名：global； API声明：export declare class HdsVisualComponentAttribute 差异内容：NA | 类名：global； API声明：export declare class HdsVisualComponentAttribute 差异内容：form | api/@hms.hds.HdsVisualComponent.d.ets |
| API卡片权限变更 | 类名：HdsVisualComponentAttribute； API声明：scene(sceneType: HdsSceneType, controller: HdsSceneController, callback?: HdsSceneFinishCallback, frameRateRange?: hdsEffect.ExpectedFrameRateRange): HdsVisualComponentAttribute; 差异内容：NA | 类名：HdsVisualComponentAttribute； API声明：scene(sceneType: HdsSceneType, controller: HdsSceneController, callback?: HdsSceneFinishCallback, frameRateRange?: hdsEffect.ExpectedFrameRateRange): HdsVisualComponentAttribute; 差异内容：form | api/@hms.hds.HdsVisualComponent.d.ets |
| API卡片权限变更 | 类名：global； API声明：export declare const HdsVisualComponent: HdsVisualComponentInterface; 差异内容：NA | 类名：global； API声明：export declare const HdsVisualComponent: HdsVisualComponentInterface; 差异内容：form | api/@hms.hds.HdsVisualComponent.d.ets |
