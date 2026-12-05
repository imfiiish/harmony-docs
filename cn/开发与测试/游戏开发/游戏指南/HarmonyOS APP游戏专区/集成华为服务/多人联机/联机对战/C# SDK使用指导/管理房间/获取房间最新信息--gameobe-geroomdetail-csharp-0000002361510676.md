---
title: "获取房间最新信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-geroomdetail-csharp-0000002361510676
fileName: gameobe-geroomdetail-csharp-0000002361510676
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:32"
---
# 获取房间最新信息

本章将指导您实现获取房间最新信息的功能。

#### 前提条件

玩家已进入房间。

#### 开发步骤

调用

Room.Update

方法获取房间最新信息。

```
Global.Room.Update(res => // 通过Global类的Room属性获取Room对象，绑定监听事件
{
	if (res.RtnCode == 0)
	{
		// 获取玩家房间最新信息成功，执行相关的游戏处理逻辑
	}
	else
	{
		// 获取玩家房间最新信息失败
	}
});
```
