---
title: "录屏帧率是否有限制，如何设置最大帧率"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-media-8
fileName: faqs-media-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 媒体（Media ）"
updated: "2026-10-27 03:22:36"
---
# 录屏帧率是否有限制，如何设置最大帧率

可以调用OH_AVScreenCapture_SetMaxVideoFrameRate()设置录屏时的最大帧率，实际帧率受限于设备能力，具体规格可参考[设置录屏时的最大帧率](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_setmaxvideoframerate)。录屏的帧率需同时满足编解码的规格，请参考[设置正确的视频帧率](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/obtain-supported-codecs#设置正确的视频帧率)。
