---
title: "JS（小游戏）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voicetotext-minigame-0000002393227189
fileName: games-gamemme-voicetotext-minigame-0000002393227189
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 语音转文本"
updated: "2026-10-26 08:59:12"
---
# JS（小游戏）

#### 前提条件

- 您已开启语音转文本功能。
- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。
- 您已开通机器学习服务。
- 您已申请白名单。
  当您的应用为JS小游戏或C#小游戏，且需要使用语音转文本功能时，需要申请白名单才可以获取语音转文本完成后的文本内容。请联系华为运营进行申请，或通过AI助手在线提单。

#### 开发步骤

1. 调用GameMediaEngine.uploadAudioMsgFile方法上传语音消息文件。
  ```
  gameMediaEngine.uploadAudioMsgFile('xxxxx', 5000);
  ```
2. 语音消息文件上传时，可在GameMediaEngine.on接口中监听“onUploadAudioMsgFile”事件，实现该事件的回调处理以获取相应的fileId。
  ```
  GameMediaEngine.on("onUploadAudioMsgFile", (filePath: string, fileId: string, code: number, msg: string) =>   {
      console.log('onUploadAudioMsgFile: filePath=' + filePath + ', fileId=' + fileId + ', code=' + code + ', msg=' + msg);
  });
  ```
3. 调用GameMediaEngine.startAudioMessageToText方法开始语音消息转文本。
  语音的时间最长60s，超过60s将转文本失败。
  ```
  gameMediaEngine.startAudioMessageToText(fileId, languageCode);// 语言编码只支持zh和en-US两种
  ```
4. 当转写文本完成时，可在GameMediaEngine.on接口中监听“onAudioMessageToText”事件，并实现该事件的回调处理。
  ```
  GameMediaEngine.on("onAudioMessageToText", (code: number, msg: string, text: string, fileId: string) =>   {
      console.log('onAudioMessageToText: code=' + code + ', msg=' + msg + ', text:' + text);
  })
  ```
