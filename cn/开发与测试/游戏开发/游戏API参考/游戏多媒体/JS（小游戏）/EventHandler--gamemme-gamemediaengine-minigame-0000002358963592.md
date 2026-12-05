---
title: "EventHandler"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-minigame-0000002358963592
fileName: gamemme-gamemediaengine-minigame-0000002358963592
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏）"
updated: "2026-10-26 08:59:35"
---
# EventHandler

| Class Info |
| --- |
| export class GameMediaEngine implements IGameMediaEngine 游戏多媒体对象。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| Promise<GameMediaEngine> | [create](#section366172114616)(options: [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496)) 创建游戏多媒体对象。 |

#### Methods

#### create

| Method |
| --- |
| create(options: [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496)): Promise<GameMediaEngine> 创建游戏多媒体对象。 |

**Parameters**

| Name | Description |
| --- | --- |
| options | 多媒体对象创建参数。 |

Return

| Type | Description |
| --- | --- |
| Promise<GameMediaEngine> | 创建的游戏多媒体对象。 |

**Sample Code**

```
const options: EngineCreateParams = {
  openId: '123',
  audioId: 'demo'，
  appId: '1230987',
  clientId: '1a2b3c**4d5e6f',
  clientSecret: 'a0b9c8***d7e6f5'
};
const gameMediaEngine = await GameMediaEngine.create(options);
```
