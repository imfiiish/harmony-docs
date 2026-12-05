---
title: "音频声音大小不符合调节预期"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-30
fileName: faqs-audio-30
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:40"
---
# 音频声音大小不符合调节预期

#### 问题现象

在音频播放场景，通过音量侧键调节大小无效。如将声音调节至最小，依旧有声音播放。

#### 背景知识

- 音频管理：音频管理提供基础的音频控制能力，包括音量调节、设备管理、数据采集及渲染。
- StreamUsage：音频流使用类型的枚举。
  | 名称 | 值 | 说明 | 使用音量类型 |
  | --- | --- | --- | --- |
  | STREAM_USAGE_MUSIC | 1 | 音乐 | 媒体语音 |
  | STREAM_USAGE_VOICE_ASSISTANT | 3 | 语音播报 | 小艺语音 |
- 音频常用日志：
  | 日志关键字 | 说明 |
  | --- | --- |
  | volume key event/volume : x | 音量调节事件/调节大小x |
  | adev_set_voice_volume | 音频播放音量大小 |
  | StreamClientState.*usage | 音频流类型 |

#### 问题定位

查看日志StreamClientState.*usage:，确认音频流类型。如果usage为3，音频流类型设置为语音播报(STREAM_USAGE_VOICE_ASSISTANT)，而音量侧键调节的是媒体类型的音量（默认）。

```
[Create]StreamClientState for Renderer::Create. content: 0, usage: 3, flags: 0, uid: -1
[SetParams]StreamClientState for Renderer::SetParams.
```

#### 分析结论

音频流类型被设置为语音播报，而音量侧键调节的是媒体类型，导致音量键调节音频声音无效。

#### 修改建议

建议应用参考[播放音频流类型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/using-right-streamusage-for-playback)修改usage为媒体类型。
