---
title: "语音变声"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voiceconversion-harmonyos-0000002360061576
fileName: games-gamemme-voiceconversion-harmonyos-0000002360061576
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:32"
---
# 语音变声

游戏多媒体语音变声能力，通过对实时语音进行变声处理，可让聊天环境变得更加有趣，提升语音体验。目前，游戏多媒体提供了机器人、怪兽、萝莉等多款声音特效。

#### 前提条件

- 您已集成游戏多媒体基础SDK、实时语音和变声模块。
- 您已创建游戏多媒体实例。
- 您已加入房间。

- 如需测试变声效果，需开启麦克风。

#### 开发步骤

1. 调用GameMediaEngine.enableVoiceConversion方法开启/关闭房间内语音变声。
  ```
  gameMediaEngine.enableVoiceConversion(roomId, voiceType); // roomId：自定义的房间ID;voiceType：变声类型,原声类型表示关闭变声，其他枚举值请参考VoiceType
  ```
2. 如需查询当前房间的变声类型，可通过调用GameMediaEngine.getVoiceConversionType方法获取。如变声类型为原声类型，则表示已关闭变声。
  ```
  const type: VoiceType = await gameMediaEngine.getVoiceConversionType(roomId); // roomId：自定义的房间ID
  ```
3. 如需测试变声效果，可通过调用GameMediaEngine.enableEarsBack方法开启耳返，即可听到发声者自己的语音变声效果。
  ```
  gameMediaEngine.enableEarsBack(true);
  ```
4. 如需查询耳返是否已开启，可通过调用GameMediaEngine.isEarsBackEnable方法获取耳返的开启状态。
  ```
   const status: boolean = await gameMediaEngine.isEarsBackEnable();
  ```
