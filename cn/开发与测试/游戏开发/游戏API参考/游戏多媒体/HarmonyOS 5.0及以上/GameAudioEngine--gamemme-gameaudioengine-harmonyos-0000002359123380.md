---
title: "GameAudioEngine"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gameaudioengine-harmonyos-0000002359123380
fileName: gamemme-gameaudioengine-harmonyos-0000002359123380
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:35"
---
# GameAudioEngine

| Class Info |
| --- |
| export class GameAudioEngine 游戏多媒体语音消息类。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| static number | [init](#section366172114616)() 初始化语音消息特性。 |

#### Methods

#### init

| Method |
| --- |
| static init(): number 初始化语音消息特性。 |

Return

| Type | Description |
| --- | --- |
| number | 初始化结果，具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)。 |

Sample Code

```
let audioEngineCode = GameAudioEngine.init();
    if (audioEngineCode != HWPGMEError.SUCCESS) {
      console.log(`init GameAudioEngine error, code = ` + audioEngineCode);
      return;
    }
```
