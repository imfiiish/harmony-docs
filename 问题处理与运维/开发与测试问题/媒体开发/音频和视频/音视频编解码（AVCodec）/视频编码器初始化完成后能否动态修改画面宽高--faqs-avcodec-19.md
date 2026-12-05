---
title: "视频编码器初始化完成后能否动态修改画面宽高"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-avcodec-19
fileName: faqs-avcodec-19
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音视频编解码（AVCodec）"
updated: "2026-10-27 03:22:38"
---
# 视频编码器初始化完成后能否动态修改画面宽高

#### 问题现象

视频编码器在初次配置完宽高并且启动后，是否还能在编码器编码过程中动态修改配置的画面宽高？

#### 解决方案

编码器在编码过程中可以动态修改配置的画面宽高，其中修改方式可以分为以下几种场景。通过[OH_AVCapability_IsHardware](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avcapability-h#oh_avcapability_ishardware)函数区分视频编码器是硬件编码器还是软件编码器。

1. 如果视频编码器为硬件编码器且修改后的宽高比初次配置的宽高都要小，则无需重新配置参数，只需要直接传入新的yuv图片即可，输入的图片宽高是多少，输出的宽高就是多少。
2. 如果视频编码器为硬件编码器且修改后的宽或高大于初次配置的宽或高，或者视频编码器为软件编码器，则需要重新配置参数，步骤流程为通过OH_VideoEncoder_Reset函数将编码器状态机调整为Initialized状态，然后再通过OH_VideoEncoder_Configure函数配置新参数。具体可参考：视频编码器Surface模式中步骤15：调用OH_VideoEncoder_Reset()重置编码器。

#### 总结

| 编码器类型 | 新配置宽高变化 | 宽高配置修改方法 |
| --- | --- | --- |
| 硬件编码器 | 新宽 ≤ 旧宽 且 新高 ≤ 旧高 | 无需重新配置，直接传入新图片。 |
| 硬件编码器 | 新宽 > 旧宽 或 新高 > 旧高 | 需要重置编码器后，重新配置宽高参数。 |
| 软件编码器 | 新宽 ≠ 旧宽 或 新高 ≠ 旧高 | 需要重置编码器后，重新配置宽高参数。 |
