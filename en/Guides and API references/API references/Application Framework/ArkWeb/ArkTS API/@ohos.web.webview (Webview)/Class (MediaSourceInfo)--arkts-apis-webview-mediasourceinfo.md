---
title: "Class (MediaSourceInfo)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-mediasourceinfo
fileName: arkts-apis-webview-mediasourceinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:57:49"
---
# Class (MediaSourceInfo)

MediaSourceInfo is a data class that represents media source information. In web media playback scenarios, the MediaSourceInfo class encapsulates the basic information of a media source, helping applications understand the type, address, and format of the media source. Based on this information, applications can create a custom player and start playback.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- The sample effect is subject to the actual device.

#### Attributes

**System capability**: SystemCapability.Web.Webview.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type12+ | [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#sourcetype12) | No | No | Type of the media source. |
| source12+ | string | No | No | Address of the media source. |
| format12+ | string | No | No | Media source format, which may be empty. The developer needs to determine the format. |

**Example**

```
// xxx.ets
import { webview } from '@kit.ArkWeb';

const mediaInfo: webview.MediaSourceInfo = {
  type: webview.SourceType.URL,
  source: 'https://example.com/video.mp4',
  format: 'mp4'
};
```
