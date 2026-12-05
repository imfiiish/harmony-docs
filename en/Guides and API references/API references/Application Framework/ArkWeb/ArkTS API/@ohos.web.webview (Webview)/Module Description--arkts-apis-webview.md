---
title: "Module Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview
fileName: arkts-apis-webview
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:56:19"
---
# Module Description

The WebView module is a Web control capability module provided by the HarmonyOS ArkWeb framework, used to programmatically control the behavior of Web components on the application side. This module does not involve the display and rendering of web pages (the display capability is provided by the Web component), but focuses on the control logic during the operation of Web components, including page loading and navigation, JavaScript script execution and bidirectional message communication, cookie and storage management, download task management, network request interception and custom responses, proxy configuration, geolocation permission management, ad filtering, forward and backward cache, media playback hosting, PDF generation, and other capabilities.

When developers use Web components to display web page content, if they need to intervene, monitor, or extend web page behavior on the application side (for example, sending messages to web pages, intercepting specific Scheme requests and returning local resources, managing the download process, configuring proxies, controlling cache policies, etc.), they should implement this through the Controller and various Manager/Delegate classes provided by this module.

For the web page display capability, see [component description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web).

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The sample effect is subject to the actual device.
- Static methods must be used on the user interface (UI) thread.

This module provides the following common functionalities for web control:

- AdsBlockManager: Ad filtering configuration.
- AIPageCommand: JSON command protocol supported by executeAIPageCommand.
- BackForwardCacheOptions: Forward and backward cache configuration.
- BackForwardCacheSupportedFeatures: Features supported for configuring forward and backward cache.
- GeolocationPermissions: Geolocation permission configuration.
- JsMessageExt: JavaScript execution result.
- MediaSourceInfo: Media source information.
- NativeMediaPlayerSurfaceInfo: Rendering information when the application takes over media playback.
- PdfData: Generated PDF output data.
- ProxyConfig: Network proxy configuration.
- ProxyController: Network proxy controller.
- WebviewController: Web component controller.
- WebCookieManager: Cookie management.
- WebDataBase: Database management.
- WebDownloadDelegate: Download task status event.
- WebDownloadItem: Download task.
- WebDownloadManager: Download task management.
- WebHttpBodyStream: HTTP request body.
- WebMessageExt: Data object for communication between the frontend and application.
- WebResourceHandler: Resource loading control.
- WebSchemeHandler: Request interceptor of a specified scheme.
- WebSchemeHandlerRequest: Request intercepted by the interceptor.
- WebSchemeHandlerResponse: Custom responses for intercepted requests.
- WebStorage: Storage operation API of the Web component.
- BackForwardList: History information list.
- NativeMediaPlayerBridge: Bridge API for taking over web media players.
- NativeMediaPlayerHandler: Event API for taking over web media players.
- WebMessagePort: Message port between the web page and application.

#### Required Permissions

**ohos.permission.INTERNET**, required for accessing online web pages. For details about how to apply for a permission, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

#### Modules to Import

```
import { webview } from '@kit.ArkWeb';
```

**System capability**: SystemCapability.Web.Webview.Core
