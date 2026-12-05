---
title: "在线匹配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayer-csharp-0000002395190569
fileName: gameobe-matchplayer-csharp-0000002395190569
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 快速匹配"
updated: "2026-10-26 08:59:30"
---
# 在线匹配

玩家个人通过发起在线匹配的方式，根据自定义规则中设置的等级、胜率等属性进行择优匹配。例如，当100个玩家选择了某一类型的游戏模式（比如排位赛等）进行匹配时，服务器根据这100个玩家的等级和胜率等自定义条件，为玩家进行匹配。

#### 前提条件

- 您已初始化联机对战SDK。
- 您已在HarmonyOS 开发者中心配置匹配规则。

#### 开发步骤

1. 调用Client.MatchPlayer方法进行在线匹配，并注册Client.OnMatch监听回调用于监听匹配结果。
  - 由于在线匹配方式需要和HarmonyOS 开发者中心中配置的匹配规则配合使用，因此在线匹配参数中的属性需要与MatchCode所属规则中配置的玩家属性一一对应。
  - Client.OnMatch监听接口同时监听在线匹配和组队匹配的匹配结果，若您的游戏中同时存在在线匹配和组队匹配的场景，只需注册一次即可。
  ```
  Dictionary<string, string> matchParams = new Dictionary<string, string>(); // 自定义匹配参数，最多支持5条
  matchParams.Add("level", "10"); // 匹配参数的属性需要与matchCode所属规则中配置的属性一一对应
  matchParams.Add("matchRule", "{matchRule}");
  
  MatchPlayerConfig matchPlayerConfig = new MatchPlayerConfig()
  {
  	MatchCode = "{MatchCode}",
  	PlayerInfo = new MatchPlayerInfoParam
  	{
  		PlayerId = "{PlayerId}",
  		MatchParams = matchParams
  	},
          teamInfo = new MatchTeamInfoParam  // 仅非对称匹配时需要设置teamInfo，用于存放队伍编号值
  	{
  		MatchParams = {
  			teamNumber = "{teamNumber}", // 即matchCode所属规则中配置的队伍编号值
  		}
  	}
  };
  PlayerConfig playerConfig = new PlayerConfig
  {
  	CustomPlayerStatus = {CustomPlayerStatus},
  	CustomPlayerProperties = "{CustomPlayerProperties}"
  };
  
  Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
  client.MatchPlayer(matchPlayerConfig, playerConfig, response =>
  {
  	if (response.RtnCode == 0)
  	{
  		// 匹配成功逻辑
  	}
  	else
  	{
  		// 匹配失败逻辑
  	}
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
                      Global.Room = response.Room;
                  }
                  else
                 {
                      // 匹配超时等其他匹配异常
                  }
              };
  ```
