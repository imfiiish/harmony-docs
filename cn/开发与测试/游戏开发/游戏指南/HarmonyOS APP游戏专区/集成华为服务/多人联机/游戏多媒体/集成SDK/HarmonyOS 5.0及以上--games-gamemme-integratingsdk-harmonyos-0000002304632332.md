---
title: "HarmonyOS 5.0及以上"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-integratingsdk-harmonyos-0000002304632332
fileName: games-gamemme-integratingsdk-harmonyos-0000002304632332
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 集成SDK"
updated: "2026-10-26 08:59:03"
---
# HarmonyOS 5.0及以上

HarmonyOS 5.0及以上的游戏如需实现实时语音、实时信令、语音消息、效果音播放、语音转文本功能，可以集成游戏多媒体服务SDK。该SDK仅支持基于Stage应用模型进行应用开发，具体请参见[应用模型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/application-models)。

#### 开发准备

- DevEco Studio：4.1.3.400及以上版本
- HarmonyOS SDK（API Version 12及以上）
- 测试设备：安装HarmonyOS 5.0及以上系统的手机
- OHPM客户端：1.4.0及以上版本

#### 集成步骤

1. 下载游戏多媒体SDK包，并解压压缩包。
2. 在DevEco工程中的entry目录下新建一个文件夹，根据实现需要添加依赖包。
  | 依赖包 | 说明 |
  | --- | --- |
  | mmesdk_common.har | 游戏多媒体服务基础SDK，必须集成。 |
  | mmesdk_audio_msg.har | 游戏多媒体服务语音消息模块，实现语音消息、语音变声功能时集成。 |
  | mmesdk_voice.har | 游戏多媒体服务实时语音模块，实现实时语音、效果音播放、3D音效和语音变声功能时集成。 |
  | mmesdk_rtm.har | 游戏多媒体服务实时信令模块，实现实时信令功能时集成。 |
  | mmesdk_spatial_sound.har | 游戏多媒体服务3D音效模块，实现3D音效功能时集成。 注意： 实现3D音效功能时还需集成[游戏多媒体服务实时语音模块](#ZH-CN_TOPIC_0000002382173737__zh-cn_topic_0000001717945166_p9472183931311)。 |
  | mmesdk_voice_conversion.har | 游戏多媒体服务语音变声模块，实现语音变声功能时集成。 注意： 实现语音变声功能时还需集成[游戏多媒体服务实时语音模块](#ZH-CN_TOPIC_0000002382173737__zh-cn_topic_0000001717945166_p9472183931311)**或**[游戏多媒体服务语音消息模块](#ZH-CN_TOPIC_0000002382173737__zh-cn_topic_0000001717945166_p1447123912134)。 |
3. 在Module的oh-package.json5中引用游戏多媒体SDK包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/gbRUt0lHTEG6lYpd7M7nGw/zh-cn_image_0000002394424121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=C64DFE28E6C6CF957BB1F603ED42F3053971D0B4DC4E4C84A5D02D2CF65037F2)
  ```
  "dependencies": {
      "@ohos/hms-multimediaengine-common": "file:libs/mmesdk_common.har", // mmesdk_common.har：游戏多媒体服务基础SDK，必须集成
      "@ohos/hms-multimediaengine-voice": "file:libs/mmesdk_voice.har", // mmesdk_voice.har：游戏多媒体服务实时语音模块，实现实时语音、效果音播放、3D音效和语音变声功能时集成（可选）
      "@ohos/hms-multimediaengine-audio-msg": "file:libs/mmesdk_audio_msg.har", // mmesdk_audio_msg.har：游戏多媒体服务语音消息模块，实现语音消息、语音变声功能时集成（可选）
      "@ohos/hms-multimediaengine-rtm": "file:libs/mmesdk_rtm.har", // mmesdk_rtm.har：游戏多媒体服务实时信令模块，实现实时信令功能时集成（可选）
      "@ohos/hms-multimediaengine-spatial-sound": "file:../mmesdk_spatial_sound.har", // mmesdk_spatial_sound.har: 游戏多媒体服务3D音效模块，实现3D音效功能时集成（可选）
      "@ohos/hms-multimediaengine-voice-conversion": "file:../mmesdk_voice_conversion.har", // mmesdk_voice_conversion.har: 游戏多媒体服务语音变声模块，实现语音变声功能时集成（可选）
  }
  ```
4. 在项目工程根目录下的oh-package.json5文件中添加overrides配置，强制指定游戏多媒体服务基础SDK依赖。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/de3ECR2ER--8lpDkqj95Ww/zh-cn_image_0000002360944052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=56ACC191F9B44F97D511F1945329F3E8AA5C3B688E3225CC25FEEAAEE7DD9161)
  ```
  // 强制指定游戏多媒体服务基础SDK依赖
  "overrides": {
      "@ohos/hms-multimediaengine-common": "file:./entry/libs/mmesdk_common.har"
    },
  ```

#### 添加权限

在实现游戏多媒体SDK语音消息功能前，您还需要在module.json5文件中申请如下权限。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/-sbONqnAT_mCTkLX3Z9hTw/zh-cn_image_0000002394543993.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BFA780B6D20FFA1E00F98E41A5893CE805AEEAA2DAD1801C506F6AB2F3B12DB)

```
"requestPermissions": [
  {
    "name": "ohos.permission.INTERNET"
  },
  {
     "name": "ohos.permission.MICROPHONE"
  }
]
```
