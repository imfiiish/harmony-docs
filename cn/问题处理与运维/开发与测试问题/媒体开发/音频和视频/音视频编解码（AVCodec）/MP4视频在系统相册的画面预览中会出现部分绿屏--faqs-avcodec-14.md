---
title: "MP4视频在系统相册的画面预览中会出现部分绿屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-avcodec-14
fileName: faqs-avcodec-14
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音视频编解码（AVCodec）"
updated: "2026-10-27 03:22:36"
---
# MP4视频在系统相册的画面预览中会出现部分绿屏

#### 问题现象

MP4格式视频资源在系统相册的底部画面预览中会出现部分绿屏，但播放时画面并无绿屏问题，且该视频资源在其它平台的系统相册中都不会出现画面预览绿屏的问题。

#### 背景知识

[媒体数据封装](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/audio-video-muxer)：将音频、视频等编码后的媒体数据，按指定格式存储到文件里。

stss box（Sync Sample Atom）：标识媒体流中的关键帧，提供了随机访问点标记。随机访问时，需要从关键帧开始解码，否则会花屏。stss包含了一个table，table的每个entry标识了一个sample，即媒体流的关键帧。table中的sample号是严格按照增长的顺序排列的，如果stss不存在，那么每一个sample都可以作为随机访问点，换句话说，所有的sample都会被认为是关键帧。

stss box具体内容如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/Lvob9U2vTU-KQrybrvq1xw/zh-cn_image_0000002628552688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=C432C1562999E2460A5F222A689409D8472BAFAD365C16AD30D02DEA5633DAC4)

#### 问题定位

1. 排查MP4文件资源及其关键帧信息是否正常。
2. 排查MP4文件的stss box信息是否正常。使用MP4解析工具查看stss box信息，正常MP4文件的stss box信息如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/QG0LaHFLQb6yhKgn1bfT7g/zh-cn_image_0000002658912005.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC22D04D2A43F610752B10EFEAA2367FF741F899F0775AFD04CF62DA9A93D8FE)
3. 排查业务代码里封装媒体数据的逻辑中，关键帧是否正常标记。

#### 分析结论

1. MP4文件资源正常播放，但解析该资源发现仅有一个关键帧信息。
2. 解析MP4文件资源，发现缺失stss box信息，具体信息如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/4oIeIoOqSxqQJ9q_6BvPJA/zh-cn_image_0000002628392798.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=6918ACA5206E7AFB655B3C51FB02B4FF369F7E17E4BA1E27044054A50ADC20D9)
  缺失stss表中的数据信息导致预览组件seek就近位置的帧。实际上seek到一个非关键帧的位置，解码失败导致预览出现绿屏。
3. MP4文件缺失stss box信息的原因是封装关键帧数据时，没有标记AVCODEC_BUFFER_FLAGS_SYNC_FRAME的标识。

#### 修改建议

封装关键帧数据添加标识，在传入帧数据的时候，在帧数据的信息结构[OH_AVCodecBufferAttr](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-core-oh-avcodecbufferattr)中的flag参数标记[OH_AVCodecBufferFlags](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avbuffer-info-h#oh_avcodecbufferflags)枚举类型来说明帧的类型，详细参考文档媒体数据封装中调用OH_AVMuxer_WriteSampleBuffer()，写入封装数据的步骤。
