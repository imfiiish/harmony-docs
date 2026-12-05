---
title: "C#（Native）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-record-play-audio-msg-csharp-native-0000002359707070
fileName: games-gamemme-record-play-audio-msg-csharp-native-0000002359707070
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 语音消息 > C#"
updated: "2026-10-26 08:59:26"
---
# C#（Native）

语音消息文件会占用一部分本地存储空间，建议您销毁实例时，删除本地存储的语音文件以释放存储空间。

#### 前提条件

- 您已集成游戏多媒体基础SDK和语音消息模块。
- 您已创建游戏多媒体实例。

#### 录制语音消息

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/I8wW4PShRr-WoB64Qs4T7Q/zh-cn_image_0000002360651112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C29D189B3C1E9D08919B3FB3729D489C278A8A0F419A94DA76AF98644E4C4BA)

1. 当玩家录制语音消息时，需先初始化音频存储路径。
  文件路径自行指定，音频文件仅支持.m4a格式。
  ```
  filePath = Application.temporaryCachePath + "path"+ name.m4a;
  ```
2. 音频存储路径初始化完成后，开始录制语音消息。
  - 不带变声效果： 可调用GameMediaEngine.StartRecordAudioMsg(filePath)方法开始录制语音信息。
    ```
    gameMediaEngine.StartRecordAudioMsg(filePath); // filePath:录制的音频文件本地保存地址
    ```
  - 带变声效果：可调用GameMediaEngine.StartRecordAudioMsg(filePath, voiceType)方法开始录制语音消息。
    如实时语音开启了变声特性，则语音消息不支持变声。
    ```
    gameMediaEngine.StartRecordAudioMsg(filePath, voiceType); // filePath:录制的音频文件本地保存地址; voiceType:变声类型,原声类型表示关闭变声,其他枚举值请参见API参考文档
    ```
3. 在语音消息录制过程中，如需结束录制，可通过调用GameMediaEngine.StopRecordAudioMsg方法停止录制。
  录制语音消息的最大时长为50s，超过将自动结束录音。
  ```
  gameMediaEngine.StopRecordAudioMsg();
  ```
4. 语音消息录制停止或自动结束时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onRecordAudioMsg进行了封装，您只需注册OnRecordAudioMsgCompleteEvent事件监听，并实现RecordAudioMsgCompleteCallback委托函数即可。
  为了保证语音消息录制效果，建议您此处增加一个判断，即当语音消息时长小于1秒时，提示不发送语音消息。
  ```
  // 对语音消息录制停止或自动结束事件进行监听 
  callBackHandler.OnRecordAudioMsgCompleteEvent += OnRecordAudioMsgCallback;
  
  // 监听处理
  private void OnRecordAudioMsgCallback(string fileName, int code, string msg) 
  {
      // 根据返回结果做相应业务逻辑处理
  }
  ```
5. 当语音消息录制成功后，可通过调用GameMediaEngine.UploadAudioMsgFile方法将语音消息文件上传到游戏多媒体服务器。
  上传的语音消息文件大小最大支持50MB，在游戏多媒体服务器上将会保留7天。
  ```
  gameMediaEngine.UploadAudioMsgFile(filePath, msTimeOut);// filePath:语音文件的待上传路径; msTimeOut:超时时间, 单位：ms, 取值范围[3000, 7000]
  ```
6. 语音消息文件上传时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onUploadAudioMsgFile进行了封装，您只需注册OnUploadAudioMsgFileCompleteEvent事件监听，并实现UploadAudioMsgFileCompleteCallback委托函数即可。
  ```
  // 对上传语音消息文件事件进行监听
  callBackHandler.OnUploadAudioMsgFileCompleteEvent += OnUploadAudioMsgFileCallback;
  
  // 监听处理
  private void OnUploadAudioMsgFileCallback(string filePath, string fileId, int code, string msg)
  {
      // 根据返回结果做相应业务逻辑处理
  }
  ```
7. （可选）当语音消息文件上传成功后，如需对文件进行风控检测，可通过调用GameMediaEngine.StartDetectAudioFile方法进行送检。
  ```
  gameMediaEngine.StartDetectAudioFile(string fileId); // fileId: 文件ID
  ```
8. 语音消息文件风控送检时，您可以进行相关回调处理。由于游戏多媒体SDK已对回调函数onStartDetectAudioFile进行了封装，您只需注册OnStartDetectAudioFileCompleteEvent事件监听，并实现OnStartDetectAudioFileCompleteCallback委托函数即可。
  ```
  // 对上传语音消息文件进行风控监听
  callBackHandler.OnStartDetectAudioFileCompleteEvent += OnStartDetectAudioFileCompleteCallback;
  
  // 监听处理
  private void OnStartDetectAudioFileCompleteCallback(string fileId, int code, string msg)
  {
      // 根据返回结果做相应业务逻辑处理
  }
  ```

#### 发送语音消息

语音消息文件上传完成后，会生成一个语音消息文件ID，可通过IM通道发送文件ID给其他玩家来发送语音消息。游戏多媒体SDK的实时信令功能提供了消息发送通道，语音消息也可以通过该通道完成文件ID传递，具体实现请参见[实时信令](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-rtm-overview-0000002338719289)。

#### 播放语音消息

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/PN2d--K2TmWxlkr5LVM7sw/zh-cn_image_0000002394131037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A82DB763E0F6A61B89F9A6A2A480BE4D53A13C00CA25258683E88E83CC96712)

1. 当玩家通过IM通道获取到其他玩家传递过来的语音消息文件ID后，可通过调用GameMediaEngine.DownloadAudioMsgFile方法下载该文件。
  ```
  gameMediaEngine.DownloadAudioMsgFile(fileId, filePath, msTimeOut);// fileId:文件ID; filePath:文件的存储地址; msTimeOut:超时时间, 单位：ms, 取值范围[3000, 7000]
  ```
2. 下载语音消息文件时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onDownloadAudioMsgFile进行了封装，您只需注册OnDownloadAudioMsgFileCompleteEvent事件监听，并实现DownloadAudioMsgFileCompleteCallback委托函数即可。
  ```
  // 对下载语音消息文件事件进行监听
  callBackHandler.OnDownloadAudioMsgFileCompleteEvent += OnDownloadAudioMsgFileCallback;
  
  // 监听处理
  private void OnDownloadAudioMsgFileCallback(string filePath, string fileId, int code, string msg)
  {
      // 根据返回结果做相应业务逻辑处理
  }
  ```
3. 当语音消息文件下载成功后，可通过调用GameMediaEngine.PlayAudioMsg方法播放该文件中的语音消息内容。
  ```
  gameMediaEngine.PlayAudioMsg(filePath);// filePath:播放语音的文件路径
  ```
4. 如需停止播放语音消息，可通过调用GameMediaEngine.StopPlayAudioMsg方法结束播放。
  ```
  gameMediaEngine.StopPlayAudioMsg();
  ```
5. 播放/停止播放语音消息时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onPlayAudioMsg进行了封装，您只需注册OnPlayAudioMsgCompleteEvent事件监听，并实现PlayAudioMsgCompleteCallback委托函数即可。
  ```
  // 对播放/停止播放语音消息事件进行监听
  callBackHandler.OnPlayAudioMsgCompleteEvent += OnPlayAudioMsgCompleteCallback
  
  // 监听处理
  private void OnPlayAudioMsgCompleteCallback(string filePath, int code, string msg)
  {
      // 根据返回结果做相应业务逻辑处理
  }
  ```
6. 当语音消息文件下载成功后，如需了解文件的时长和大小，可以通过调用GameMediaEngine.GetAudioMsgFileInfo方法获取文件信息。
  ```
  // filePath:获取音频文件信息的文件路径
  engine.GetAudioMsgFileInfo(filePath, new OpenHarmonyJSCallback(args => {
      OpenHarmonyJSObject data = args[0];
      string audioMsgFileInfo = data.Get<string>("data"); 
      // 处理业务逻辑
  }));
  ```
