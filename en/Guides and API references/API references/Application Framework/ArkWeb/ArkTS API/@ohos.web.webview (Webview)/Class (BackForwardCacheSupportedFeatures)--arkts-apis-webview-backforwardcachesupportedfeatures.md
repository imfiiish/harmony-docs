---
title: "Class (BackForwardCacheSupportedFeatures)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-backforwardcachesupportedfeatures
fileName: arkts-apis-webview-backforwardcachesupportedfeatures
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:57:19"
---
# Class (BackForwardCacheSupportedFeatures)

BackForwardCacheSupportedFeatures is a configuration class in the ArkWeb framework used to selectively allow pages that use specific web features to enter the Back/Forward Cache (BFCache). By default, pages using features such as native embed or media takeover are blocked from entering BFCache, because the browser cannot safely save and restore these complex states bound to system controls. By setting the properties in this class, developers can explicitly allow pages with these features to enter BFCache, but they must manage the lifecycle of the related system controls themselves to avoid resource leaks. For the complete sample code, see [enableBackForwardCache](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#enablebackforwardcache12).

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- The sample effect is subject to the actual device.

#### Attributes

**System capability**: SystemCapability.Web.Webview.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| nativeEmbed12+ | boolean | No | No | Whether to allow pages that use same-layer rendering to enter BFCache. If allowed, you need to maintain the lifecycle of the system controls created for same-layer rendering elements to avoid resource leaks. true: allowed, false: not allowed. Default value: false. |
| mediaTakeOver12+ | boolean | No | No | Whether to allow pages that use video hosting to enter BFCache. If allowed, you need to maintain the lifecycle of the system controls created for video elements to avoid resource leaks. true: allowed, false: not allowed. Default value: false. |

#### constructor12+

constructor()

Constructs a **BackForwardCacheSupportedFeatures** object.

**System capability**: SystemCapability.Web.Webview.Core
