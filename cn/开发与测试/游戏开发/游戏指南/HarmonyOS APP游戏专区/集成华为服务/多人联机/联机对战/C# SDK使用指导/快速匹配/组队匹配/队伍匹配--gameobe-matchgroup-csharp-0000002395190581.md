---
title: "队伍匹配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchgroup-csharp-0000002395190581
fileName: gameobe-matchgroup-csharp-0000002395190581
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:34"
---
# 队伍匹配

玩家还可以先组建队伍，然后通过发起组队匹配的方式，并根据自定义规则中设置的等级、胜率等属性进行择优匹配。此种方式主要适用于好友组队开黑等玩法。

#### 前提条件

- 您已在HarmonyOS 开发者中心配置匹配规则。
- 玩家已创建队伍。

#### 开发步骤

1. 调用Client.MatchGroup方法进行组队匹配，并注册Client.OnMatch监听回调用于监听匹配结果。
  - 由于在线匹配方式需要和HarmonyOS 开发者中心中配置的匹配规则配合使用，因此在线匹配参数中的属性需要与MatchCode所属规则中配置的玩家属性一一对应。
  - Client.OnMatch监听接口同时监听在线匹配和组队匹配的匹配结果，若您的游戏中同时存在在线匹配和组队匹配的场景，只需注册一次即可。
  ```
  // 创建匹配信息
  MatchPlayerInfoParam matchPlayerInfoParam = new MatchPlayerInfoParam();
  matchPlayerInfoParam.PlayerId = "{PlayerId}";
  
  Dictionary<string, string> matchParams = new Dictionary<string, string>();
  matchParams.Add("level", "{level}"); // 匹配参数的属性需要与matchCode所属规则中配置的属性一一对应
  matchPlayerInfoParam.MatchParams = matchParams;
  
  MatchPlayerInfoParam[] playerInfos = new MatchPlayerInfoParam[1];
  playerInfos[0] = matchPlayerInfoParam;
  
  // 封装 matchGroupConfig
  MatchGroupConfig matchGroupConfig = new MatchGroupConfig();
  matchGroupConfig.MatchCode = "{MatchCode }"; // matchCode为HarmonyOS 开发者中心上已配置的匹配规则对应的Code
  matchGroupConfig.PlayerInfos = playerInfos;
  
  // 封装 playerConfig
  PlayerConfig playerConfig = new PlayerConfig();
  playerConfig.CustomPlayerStatus = {CustomPlayerStatus};
  playerConfig.CustomPlayerProperties = "{CustomPlayerProperties}";
  
  Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
  client.MatchGroup(matchGroupConfig, playerConfig, response => {
  	Debug.Log("组队匹配中：" + Util.ErrorMessage(response));
          // 开始匹配
  });
  client.OnMatch = response =>
              {
                  if ((int) ErrorCode.PLAYER_MATCH_CANCELED == response.RtnCode) {
                      // 匹配取消
                  }
                  else if ((int) ErrorCode.COMMON_OK == response.RtnCode || 
                           (int) ErrorCode.PLAYER_MATCH_CANCEL_WHEN_SUCCESS == response.RtnCode) 
                  {
                      // 匹配成功
                  }
                  else
                 {
                      // 匹配超时等其他匹配异常
                  }
              };
  ```
2. 当队长发起组队匹配时，队伍中的其他成员可通过实现Group.OnMatchStart委托监听该事件，并调用Client.MatchGroup方法发起组队匹配。
  ```
  Global.Group.OnMatchStart = OnMatchStart;
  void OnMatchStart() {
  	if (!this.isOwner) {
  		// 匹配开始，队伍成员发起组队匹配
                  Global.client.MatchGroup(matchGroupConfig, playerConfig, response => {
  	                if (response.RtnCode == 0)
  	                {
  		                // 匹配成功逻辑
  	                }
  	                else
  	                {
  		                // 匹配失败逻辑
  	                }
                  });
  	}
  }
  ```
