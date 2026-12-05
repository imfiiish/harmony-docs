---
title: "AudioRenderer播放控制与跳转帧接口常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/audio-kit-faq-0004
fileName: audio-kit-faq-0004
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio） > 常见问题"
updated: "2026-10-27 03:22:49"
---
# AudioRenderer播放控制与跳转帧接口常见问题

**Q：AudioRenderer是否有跳转到某一帧的接口？**

**A**：AudioRenderer底层不支持跳转到某一帧。AudioRenderer接口由客户端主动发送数据，完成后即开始播放。而AvPlayer支持跳转到某一帧，因为它有数据源，例如文件。可使用avPlayer.seek()方法跳转到指定播放位置，只能在prepared/playing/paused/completed状态调用。从API Version 26开始，直播场景也支持[seek](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9)。

```
let seekTime: number = 1000
avPlayer.seek(seekTime,media.SeekMode.SEEK_PREV_SYNC)
```
