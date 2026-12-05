---
title: "Class (PrefetchOptions)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-prefetchoptions
fileName: arkts-apis-webview-prefetchoptions
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:58:16"
---
# Class (PrefetchOptions)

PrefetchOptions is a configuration class in the ArkWeb framework for customizing web page prefetch behavior. It is set through the prefetch-related API of [prefetchPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#prefetchpage21), and the customizable settings include whether to ignore Cache-Control: no-store in the response header and the minimum time interval between two prefetches.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 21.
- The sample effect is subject to the actual device.

#### Attributes

**System capability**: SystemCapability.Web.Webview.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| minTimeBetweenPrefetchesMs21+ | number | No | No | Sets the minimum time interval between two web page prefetches. Each time a prefetch is performed, the interval from the previous prefetch is calculated. If it is less than the set value, this prefetch is canceled. Value range: [0, 500]. When set to a negative number, the default value 0 is used. Unit: ms |
| ignoreCacheControlNoStore21+ | boolean | No | No | Sets whether to ignore Cache-Control: no-store in the response header. When set to true, it is ignored; when set to false, it is not ignored. |

#### constructor21+

constructor()

A constructor used to create a **PrefetchOptions** instance.

**System capability**: SystemCapability.Web.Webview.Core
