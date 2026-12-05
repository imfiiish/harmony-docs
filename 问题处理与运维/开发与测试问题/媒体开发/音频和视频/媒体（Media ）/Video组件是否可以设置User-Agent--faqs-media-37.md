---
title: "Video组件是否可以设置User-Agent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-media-37
fileName: faqs-media-37
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 媒体（Media ）"
updated: "2026-10-27 03:22:44"
---
# Video组件是否可以设置User-Agent

#### 问题现象

在视频播放Video组件中，是否支持自定义设置用户代理User-Agent属性？

#### 解决方案

不可以，[Video组件目前只能显示固定网络地址的视频](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-common-components-video-player#加载网络视频)，不能进行添加请求头等复杂操作。目前AVPlayer可以设置User-Agent，[通过创建mediaSource实例对象，设置媒体来源，定制HTTP请求，以键值对的形式设置User-Agent、Cookie、Referer等字段。](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/playback-url-setting-method#流媒体播放场景下设置url)另外，三方库[@ohos/ijkplayer](https://ohpm.openharmony.cn/#/cn/detail/@ohos%2Fijkplayer)也可以设置User-Agent。
