---
title: "Class (NativeMediaPlayerSurfaceInfo)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-nativemediaplayersurfaceinfo
fileName: arkts-apis-webview-nativemediaplayersurfaceinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:57:57"
---
# Class (NativeMediaPlayerSurfaceInfo)

NativeMediaPlayerSurfaceInfo uses [enableNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#enablenativemediaplayer12) to configure the surface information for same-layer rendering. This class allows an app to take over the web media playback functionality, configuring the surface ID and position information to integrate web media content with the app UI through same-layer rendering and enhance the media playback experience.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- The sample effect is subject to the actual device.

#### Attributes

**System capability**: SystemCapability.Web.Webview.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id12+ | string | No | No | ID of the surface, which is the surfaceId of the NativeImage used for same-layer rendering. For details, see [NativeEmbedDataInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#nativeembeddatainfo11). |
| rect12+ | [RectEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-i#rectevent12) | No | No | Position information of the surface, which is used to specify the display position and size of the surface during same-layer rendering. |
