---
title: "获取当前发言玩家列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-enablespeakersdetection-csharp-0000002359706978
fileName: games-gamemme-enablespeakersdetection-csharp-0000002359706978
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > C#（Native） > 语音功能"
updated: "2026-10-26 08:59:33"
---
# 获取当前发言玩家列表

通过本章的开发指导，您可实现获取房间内当前发言玩家列表的功能。

#### 前提条件

玩家已[加入](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-csharp-0000002393227073)房间。

#### 开发步骤

通过设置音量回调的时间间隔来开启音量回调，并通过音量回调接口获取当前发言玩家ID列表。

1. 调用GameMediaEngine.EnableSpeakersDetection方法开启音量回调，用于获取当前房间发言玩家列表。
  ```
  ...
  GameMediaEngine engine = GetEngineInstance();
  if (engine == null)
  {
      return;
  }
  engine.EnableSpeakersDetection(String roomId, int interval);
  ```
2. 当开启音量回调成功时，您可通过相关回调方法获得当前发言玩家的ID列表等信息，并进行相关回调处理。
  根据当前发言玩家的音量大小排序，列表中最多可展示当前4个发言玩家。
  - 所有版本SDK：由于游戏多媒体SDK已对回调函数onSpeakersDetection进行了封装，您只需注册OnSpeakersDetectionCompleteEvent事件监听，并实现OnSpeakersDetectionCompleteCallback委托函数即可。
    ```
    // 对开启音量回调事件进行监听
    GMMEEnginHolder.GetInstance().GetGameMMEEventHandler().OnSpeakersDetectionCompleteEvent += OnSpeakersDetectionImpl;
    
    // 监听处理
    private void OnSpeakersDetectionImpl(List<string> openIds) 
    {
       // 根据返回结果做相应业务逻辑处理
    }
    ```
  - 1.8.1.300（含）及以上版本游戏多媒体SDK：由于游戏多媒体SDK已对回调函数onSpeakersDetectionEx进行了封装，您只需注册OnSpeakersDetectionExCompleteEvent事件监听，并实现OnSpeakersDetectionExCompleteCallback委托函数即可。
    ```
    // 对开启音量回调事件进行监听
    GMMEEnginHolder.GetInstance().GetGameMMEEventHandler().OnSpeakersDetectionExCompleteEvent += OnSpeakersDetectionExImpl;
    
    // 监听处理
    private void OnSpeakersDetectionExImpl(List<VolumeInfo> userVolumeInfos) 
    {
       // 根据返回结果做相应业务逻辑处理
    }
    ```
