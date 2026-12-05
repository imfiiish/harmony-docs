---
title: "C#（Native）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voicetotext-csharp-native-0000002393267033
fileName: games-gamemme-voicetotext-csharp-native-0000002393267033
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 语音转文本 > C#"
updated: "2026-10-26 08:59:26"
---
# C#（Native）

#### 前提条件

- 您已开启语音转文本功能。
- 您已集成游戏多媒体基础SDK和语音消息模块。
- 您已创建游戏多媒体实例。
- 您已开通机器学习服务。

#### 开发步骤

1. 实例化VoiceParam对象，构造语音转文本的必要参数。
  ```
  VoiceParam voiceParam = new VoiceParam
  {
       LanguageCode = "zh"
  };
  ```
2. 调用GameMediaEngine.StartRecordAudioToText方法开始录音。
  录入语音的时间最长10s，超过10s将自动结束录音。
  ```
  engine.StartRecordAudioToText(voiceParam);
  ```
3. 调用GameMediaEngine.StopRecordAudioToText来停止录音，语音内容将自动转写成文本内容。
  如果录入的语音无实质内容，则将会导致语音转文本失败。
  ```
  engine.StopRecordAudioToText();
  ```
4. 当语音转文本时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onVoiceToText进行了封装，您只需注册OnVoiceToTextCompleteEvent事件监听，并实现VoiceToTextCompleteCallback委托函数即可。
  ```
  // 对语音转文本事件进行监听
  callBackHandler.OnVoiceToTextCompleteEvent += new VoiceToTextCompleteCallback(VoiceToTextImpl);
  
  // 监听处理
  void VoiceToTextImpl(string text, int code, string msg)
  {
     // 根据返回结果做相应业务逻辑处理
  }
  ```
