---
title: "HarmonyOS 5.0及以上"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voicetotext-harmonyos-0000002338511705
fileName: games-gamemme-voicetotext-harmonyos-0000002338511705
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 语音转文本"
updated: "2026-10-26 08:59:08"
---
# HarmonyOS 5.0及以上

#### 前提条件

- 您已开启语音转文本功能。
- 您已集成游戏多媒体基础SDK和语音消息模块。
- 您已创建游戏多媒体实例。
- 您已开通机器学习服务。

#### 开发步骤

1. 实例化VoiceParam对象，构造语音转文本的必要参数。
  ```
  let voiceParam: VoiceParam = {
    languageCode: 'zh'
  };
  ```
2. 调用GameMediaEngine.startRecordAudioToText方法开始录音。
  录入语音的时间最长10s，超过10s将自动结束录音。
  ```
  gameMediaEngine.startRecordAudioToText(voiceParam);
  ```
3. 调用GameMediaEngine.stopRecordAudioToText方法停止录音，语音内容将自动转写成文本内容。
  如果录入的语音无实质内容，则将会导致语音转文本失败。
  ```
  gameMediaEngine.stopRecordAudioToText();
  ```
4. 当转写文本完成时，可在EventHandler接口的onVoiceToText方法中实现该事件的回调处理。
  ```
  onVoiceToText(text: string, code: number, msg: string) {
     console.log('onVoiceToText : text=' + text + ', code=' + code + ', reason=' + msg);
  }
  ```
