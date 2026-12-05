---
title: "HarmonyOS 5.0及以上"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-engine-harmonyos-0000002304472616
fileName: games-gamemme-engine-harmonyos-0000002304472616
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 初始化"
updated: "2026-10-26 08:59:03"
---
# HarmonyOS 5.0及以上

调用相关接口需要先完成初始化，初始化是通过创建实例来实现的。

游戏多媒体语音消息功能需要使用麦克风访问权限，而麦克风权限是user_grant类型，需要动态申请，具体请参见[向用户申请权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/request-user-authorization)。

#### 前提条件

- 您已开通游戏多媒体服务。
- 您已集成游戏多媒体SDK。
- 您已向用户动态申请麦克风访问权限。

#### 创建实例

在实现游戏多媒体相关功能前，需先完成游戏多媒体实例的创建。

游戏启动后，仅需要维护一个实例即可。

1. 构造游戏多媒体实例参数。
  - 为了提升服务的安全性，初始化SDK时，您还可以通过在您的服务器中计算出签名的方式进行安全加固，增强数据防篡改能力，具体请参见使用签名初始化SDK。如果您已开启安全加固，则必须使用签名初始化SDK。
  - “clientSecret”和“cpAccessToken”传入其一即可。基于安全考虑，推荐您使用cpAccessToken。如果同时传入，将使用传入的“cpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。“cpAccessToken”主要是通过在您的服务器中编写一段调用获取Token接口的代码进行获取，具体请参见获取Token（项目级）。
  ```
  import { EngineCreateParams } from '@ohos/hms-multimediaengine-common';
  
  const options: EngineCreateParams = {
    context: uiAbilityContext         // UIAbilityContext,获取方式请参见应用上下文Context
    openId: '123',                    // 玩家ID
    appId: '123***57',                // 应用ID,具体获取可参见准备游戏信息
    clientId: '1a2b3c***4d5e6f',      // 客户端ID,具体获取可参见准备游戏信息
    clientSecret: 'a0b9c8***d7e6f5',  // 客户端ID对应的密钥,具体获取可参见准备游戏信息
    cpAccessToken: '1qa2ws***3zx3dc', // HarmonyOS 开发者中心接入凭证（推荐）
    apiKey: 'DAE***wnKd'              // API密钥（凭据）,仅实现语音转文本功能时需要,具体获取请参见准备游戏信息
  };
  ```
2. 根据使用需要，调用GameAudioEngine.init、GameVoiceEngine.init、GameRtmEngine.init、GameSpatialSoundEngine.init、GameVoiceConversionEngine.init方法初始化相关特性。
  ```
  import { GameAudioEngine } from '@ohos/hms-multimediaengine-audio-msg';
  import { GameVoiceEngine } from '@ohos/hms-multimediaengine-voice';
  import { GameRtmEngine } from '@ohos/hms-multimediaengine-rtm';
  import { GameSpatialSoundEngine } from '@ohos/hms-multimediaengine-spatial-sound';
  import { GameVoiceConversionEngine } from '@ohos/hms-multimediaengine-voice-conversion';
  
  // 使用语音消息、语音转文本特性前，需先初始化该特性
  let audioEngineCode = GameAudioEngine.init();
  if (audioEngineCode != HWPGMEError.SUCCESS) {
     console.log(`init GameAudioEngine error, code = ` + audioEngineCode);
     return;
  }
  // 使用实时语音或效果音播放特性前，需先初始化该特性
  let voiceEngineCode = GameVoiceEngine.init();
  if (voiceEngineCode != HWPGMEError.SUCCESS) {
     console.log(`init GameVoiceEngine error, code = ` + voiceEngineCode);
     return;
  }
  // 使用实时信令特性前，需先初始化该特性
  let rtmEngineCode = GameRtmEngine.init();
  if (rtmEngineCode != HWPGMEError.SUCCESS) {
     this.logs.push(`init GameRtmEngine error, code = ` + rtmEngineCode);
     return;
  }
  // 使用3D音效特性前，需先初始化该特性
  let spatialSoundEngineCode: number = GameSpatialSoundEngine.init();
  if (spatialSoundEngineCode !== HWPGMEError.SUCCESS) {
      console.log(`init GameSpatialSoundEngine error, code = ` + spatialSoundEngineCode);
      return;
  }
  // 使用语音变声特性前，需先初始化该特性
  let voiceConversionEngineCode: number = GameVoiceConversionEngine.init();
  if (voiceConversionEngineCode !== HWPGMEError.SUCCESS) {
      console.log(`init GameVoiceConversionEngine error, code = ` + voiceConversionEngineCode);
      return;
  }
  ```
3. 调用GameMediaEngine.create方法创建游戏多媒体实例。
  ```
  let gameMediaEngine: GameMediaEngine = null;
  let eventHandler: EventHandler = EventHandlerImpl.GetInstance(); // EventHandlerImpl是自定义类,详情可参考官方的Demo
  GameMediaEngine.create(options, eventHandler).then((engine) => {
    if (!engine) {
      return;
    }
    gameMediaEngine = engine;
  }).catch(e => {
  // 初始化多媒体对象异常
    console.log("code:" + e.code + ", msg:" + e.message); // 异常类型请参见HWPGMEException
  ))
  ```
4. 当创建实例完成后，可在EventHandler接口的onCreate方法中实现相关回调处理。
  ```
  onCreate(code: number, msg: string) {
    console.log('onCreate : code=' + code + ', msg=' + msg);
  }
  ```

#### 销毁实例

如需退出游戏应用，建议先完成实例销毁，减少内存资源的占用。

1. 调用GameMediaEngine.destroy方法，可销毁游戏多媒体对象。
  ```
  GameMediaEngine.destroy().then(() => {
    // 销毁对象成功
  }).catch(err => {
    // 销毁对象失败
    const {code, message} = err;
  });
  ```
2. 当销毁实例完成后，可在EventHandler接口的onDestroy方法中实现相关回调处理。
  ```
  onDestroy(code: number, msg: string) {
    console.log('onDestroy : code=' + code + ', msg=' + msg);
  }
  ```
