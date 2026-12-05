---
title: "Class (BackForwardCacheOptions)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-backforwardcacheoptions
fileName: arkts-apis-webview-backforwardcacheoptions
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:57:09"
---
# Class (BackForwardCacheOptions)

BackForwardCacheOptions is a parameter class in the ArkWeb framework used to configure the forward/backward cache (BFCache) behavior of Web components. BFCache is a page caching mechanism that caches a complete snapshot of a page (including its JavaScript state) when the user navigates forward or backward in the browsing history, enabling instant loading and significantly improving user experience. With BackForwardCacheOptions, developers can control the maximum number of pages allowed to be cached for each Web component and the maximum duration a page can remain in the cache.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- The sample effect is subject to the actual device.

**System capability**: SystemCapability.Web.Webview.Core

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| size12+ | number | No | No | Sets the maximum number of pages that each Web component can cache. The default value is 1, and the maximum configurable value is 50. When set to 0 or a negative number, the forward/backward cache feature does not take effect. The Web component reclaims the cache based on memory pressure. |
| timeToLive12+ | number | No | No | The time that a **Web** component allows a page to stay in the back-forward cache. If this parameter is set to **0** or a negative value, the back-forward cache is disabled. Default value: **600** Unit: second |

#### constructor12+

constructor()

Constructs a **BackForwardCacheOptions** object.

**System capability**: SystemCapability.Web.Webview.Core
