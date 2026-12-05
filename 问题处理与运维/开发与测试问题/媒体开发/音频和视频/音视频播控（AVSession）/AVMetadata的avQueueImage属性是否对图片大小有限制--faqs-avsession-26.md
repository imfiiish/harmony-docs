---
title: "AVMetadata的avQueueImage属性是否对图片大小有限制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-avsession-26
fileName: faqs-avsession-26
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音视频播控（AVSession）"
updated: "2026-10-27 03:22:40"
---
# AVMetadata的avQueueImage属性是否对图片大小有限制

#### 问题现象

应用接入AVSession场景下，设置通用元数据时，设置歌单封面图avQueueImage属性对图片的大小是否有限制。

#### 解决方案

创建[AVSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-avsession-avsession)后，可以在设置元数据（[AVMetadata](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10)）时设置歌单封面图（avQueueImage）。avQueueImage属性接受图片像素数据（[PixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap)）或者图片本地或网络uri路径地址（string）作为参数。

当使用[PixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap)时，需要注意目前[PixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap)序列化大小最大为128MB，超过该大小会送显失败，大小的计算方式为（宽 * 高 * 每像素占用的字节数）。

avQueueImage本身对传入的图片大小**没有限制**，参考[历史歌单](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/quick-playback#历史歌单歌单推荐)，avQueueImage图片显示规则等同于[媒体封面mediaImage](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/basic-playback-control#媒体封面)，若原图超过大小显示时系统会进行自动压缩。
