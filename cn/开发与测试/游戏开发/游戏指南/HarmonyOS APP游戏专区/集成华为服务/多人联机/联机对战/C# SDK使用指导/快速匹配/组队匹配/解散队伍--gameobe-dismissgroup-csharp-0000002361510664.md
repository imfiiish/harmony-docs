---
title: "解散队伍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-dismissgroup-csharp-0000002361510664
fileName: gameobe-dismissgroup-csharp-0000002361510664
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:33"
---
# 解散队伍

当游戏未开始时，队长可以解散当前所处的队伍。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家为队长身份。

#### 开发步骤

1. 调用Client.DismissGroup方法解散队伍。
  ```
  DismissGroupConfig dismissGroupConfig = new DismissGroupConfig {
  	GroupId = "{GroupId}"
  };
  Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
  client.DismissGroup(dismissGroupConfig, response => {
  	if (response.RtnCode == 0) {
  		// 调用解散接口成功
  	}
  	else {
  		// 调用解散接口失败
  	}
  });
  ```
2. 当队长解散当前队伍时，原队伍内其他玩家将通过实现Group.OnDismiss委托收到事件通知并自动退出队伍。
  ```
  Global.Group.OnDismiss = OnDismiss; // 通过Global类的Group属性获取Group对象，绑定监听事件
  void OnDismiss() {
      // 队长解散当前队伍
  }
  ```
