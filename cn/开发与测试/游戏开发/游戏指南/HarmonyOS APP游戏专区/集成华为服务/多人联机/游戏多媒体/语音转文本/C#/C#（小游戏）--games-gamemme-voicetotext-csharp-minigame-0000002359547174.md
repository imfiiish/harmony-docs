---
title: "C#（小游戏）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voicetotext-csharp-minigame-0000002359547174
fileName: games-gamemme-voicetotext-csharp-minigame-0000002359547174
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 语音转文本 > C#"
updated: "2026-10-26 08:59:28"
---
# C#（小游戏）

#### 前提条件

- 您已开启语音转文本功能。
- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。
- 您已开通机器学习服务。
- 您已申请白名单。
  当您的应用为JS小游戏或C#小游戏，且需要使用语音转文本功能时，需要申请白名单才可以获取语音转文本完成后的文本内容。请联系华为运营进行申请，或通过AI助手在线提单。

#### 开发步骤

1. 调用GameMediaEngineForMiniGames.UploadAudioMsgFile方法上传语音消息文件。
  ```
  engine.UploadAudioMsgFile("xxx/xxx/20231130XXXXX.m4a", 5000);
  ```
2. 上传语音消息文件时，您可以进行相关回调处理以获取相应的FileId。由于游戏多媒体SDK已对回调函数OnUploadAudioMsgFile进行了封装，您只需注册OnUploadAudioMsgFileCompleteEvent事件监听，并实现OnUploadAudioMsgFileCallback委托函数即可。
  ```
  // 对上传语音消息文件事件进行监听
  callBackHandler.OnUploadAudioMsgFileCompleteEvent += OnUploadAudioMsgFileCallback;
  
  // 监听处理
  private void OnUploadAudioMsgFileCallback(string filePath, string fileId, int code, string msg)
  {
      // 根据返回结果做相应业务逻辑处理
  }
  ```
3. 调用GameMediaEngineForMiniGames.StartAudioMessageToText方法开始语音消息转文本。
  录入语音的时间最长60s，超过60s将报错。
  ```
  engine.StartAudioMessageToText(fileId, languageCode);
  ```
4. 当语音转文本时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数OnAudioMessageToText进行了封装，您只需注册OnAudioMessageToTextCompleteEvent事件监听，并实现OnAudioMessageToTextCallback委托函数即可。
  ```
  // 对语音转文本事件进行监听
  callBackHandler.OnAudioMessageToTextCompleteEvent += OnAudioMessageToTextCallback;
  
  // 监听处理
  void OnAudioMessageToTextCallback(int code, string msg, string text, string fileId)
  {
     // 根据返回结果做相应业务逻辑处理
  }
  ```
