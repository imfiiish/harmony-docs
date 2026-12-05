---
title: "音视频适配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-universal-video-0000002630264564
fileName: games-universal-video-0000002630264564
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏的系统适配 > 自己的引擎游戏的系统适配 > 游戏核心模块适配"
updated: "2026-10-26 08:58:54"
---
# 音视频适配

#### 音频

音频适配建议引擎使用OHAudio，不推荐使用OpenSL ES。若之前已使用OpenSL ES，请参考[从OpenSL ES切换到OHAudio(C/C++)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/replace-opensles-by-ohaudio)进行切换。

- 音频播放功能参考推荐使用OHAudio开发音频播放功能(C/C++)
- 音频录制功能参考推荐使用OHAudio开发音频录制功能(C/C++)

适配过程中，需要关注引擎音频使用的音频流类型，游戏建议使用STREAM_USAGE_GAME音频流。常用的音频流类型及介绍请参见[使用合适的音频流类型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/using-right-sourcetype-for-recording)。

#### 视频

请参考[AVCodec Kit简介](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/avcodec-kit-intro)，了解音视频编解码服务，重点是视频部分。

请参考[视频解码](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/video-decoding)，在引擎中解码获取引擎渲染的原始像素数据。
