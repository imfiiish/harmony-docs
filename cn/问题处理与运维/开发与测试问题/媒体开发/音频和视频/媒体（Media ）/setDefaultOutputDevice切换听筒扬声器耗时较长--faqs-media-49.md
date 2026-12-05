---
title: "setDefaultOutputDevice切换听筒扬声器耗时较长"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-media-49
fileName: faqs-media-49
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 媒体（Media ）"
updated: "2026-10-27 03:22:46"
---
# setDefaultOutputDevice切换听筒扬声器耗时较长

#### 问题现象

使用setDefaultOutputDevice接口切换扬声器听筒时，耗时较长，中断时间较长，什么原因？

#### 背景知识

AudioRenderer的[setDefaultOutputDevice](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setdefaultoutputdevice12)支持应用切换听筒和扬声器设备。

#### 问题定位

- 根据hilog日志，搜索[SetDefaultOutputDevice]set to找到切换设备的地方。
- 日志中发现有6条音频输出流，并且有4条是usage等于17-VoIP视频通话流，音频流类型可查看StreamUsage。
  ```
  I C02B8B/audio_server/AudioCoreService: [comm][DeviceFetchStart] by SetDefaultOutputDevice for 6 output streams
  ```
- 输出设备切换时，会对每个音频输出流做静音操作，避免切换时的杂音，可查看到日志中存在多条静音与取消静音操作日志，音频流切换时间是累计的，共耗时约1.1s，有明显的中断。
  ```
  I C02B89/audio_server/AudioRenderSink: [SetSinkMuteForSwitchDevice]set primary mute 1 // 静音操作
  ...
  I C02B89/audio_server/AudioRenderSink: [SetSinkMuteForSwitchDevice]set voip mute 0 // 取消静音操作
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/fDTKZaHgSoSA8J2RwhgX-Q/zh-cn_image_0000002658792059.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8AD6D29DD78FA159B03B72A8E1B79210A4379D0F90B08343C81A34515530896)

#### 分析结论

应用起了多条音频输出流，切换设备时每条音频流会有静音和取消静音操作，操作耗时会累计，出现明显中断现象。

#### 修改建议

应用侧排查，不使用的音频流及时[release释放](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#release8)掉，避免切换耗时。
