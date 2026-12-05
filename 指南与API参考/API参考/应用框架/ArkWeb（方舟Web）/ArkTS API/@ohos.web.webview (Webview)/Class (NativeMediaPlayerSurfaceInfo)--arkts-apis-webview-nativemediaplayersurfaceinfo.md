---
title: "Class (NativeMediaPlayerSurfaceInfo)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-nativemediaplayersurfaceinfo
fileName: arkts-apis-webview-nativemediaplayersurfaceinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkWeb（方舟Web） > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-11-30 07:21:11"
---
# Class (NativeMediaPlayerSurfaceInfo)

NativeMediaPlayerSurfaceInfo 使用[enableNativeMediaPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-attributes#enablenativemediaplayer12)来进行同层渲染的 surface 信息配置。该类允许应用接管网页媒体播放功能，通过配置 surface 的 id 和位置信息，实现网页媒体内容与应用界面的同层渲染融合，提升媒体播放体验。

- 本模块首批接口从API version 9开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。
- 本Class首批接口从API version 12开始支持。
- 示例效果请以真机运行为准。

#### 属性

**系统能力：** SystemCapability.Web.Webview.Core

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| id12+ | string | 否 | 否 | surface的id，用于同层渲染的NativeImage的surfaceId。 详见[NativeEmbedDataInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-i#nativeembeddatainfo11)。 |
| rect12+ | [RectEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-i#rectevent12) | 否 | 否 | surface的位置信息，用于指定同层渲染时surface的显示位置和尺寸。 |
