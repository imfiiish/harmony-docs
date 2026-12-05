---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-t
fileName: arkts-basic-components-web-t
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:51"
---
# Types

- The initial APIs of this component are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- The sample effect is subject to the actual device.

#### WebviewController9+

type WebviewController = import('../api/@ohos.web.webview').default.WebviewController

Defines methods for the web controller.

**System capability**: SystemCapability.Web.Webview.Core

| Type | Description |
| --- | --- |
| [import('../api/@ohos.web.webview').default.WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller) | Used to control the behavior of the **Web** component. A **WebviewController** object can control only one **Web** component. Methods (except static methods) on the **WebviewController** can be called only after the **Web** component is bound to the **WebviewController**. |

#### OnAdsBlockedCallback12+

type OnAdsBlockedCallback = (details: AdsBlockedDetails) => void

Defines a callback invoked when ads are blocked on the web page.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| details | [AdsBlockedDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#adsblockeddetails12) | Yes | Detailed information about the blocked ads when ads are blocked. |

#### OnSslErrorEventCallback12+

type OnSslErrorEventCallback = (sslErrorEvent: SslErrorEvent) => void

Defines a callback invoked when an SSL error occurs during resource loading.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sslErrorEvent | [SslErrorEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#sslerrorevent12) | Yes | Details about the callback invoked when an SSL error occurs during resource loading. |

#### OnVerifyPinCallback22+

type OnVerifyPinCallback = (verifyPinEvent: VerifyPinEvent) => void

Callback triggered to notify the user of PIN authentication.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| verifyPinEvent | [VerifyPinEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#verifypinevent22) | Yes | Details of the callback triggered to notify the user of PIN authentication. |

#### OnContextMenuHideCallback11+

type OnContextMenuHideCallback = () => void

Defines a callback invoked when the context menu is hidden.

**System capability**: SystemCapability.Web.Webview.Core

#### OnRenderProcessNotRespondingCallback12+

type OnRenderProcessNotRespondingCallback = (data : RenderProcessNotRespondingData) => void

Defines a callback invoked when the rendering process does not respond.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | [RenderProcessNotRespondingData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#renderprocessnotrespondingdata12) | Yes | Detailed information about the unresponsive rendering process. |

#### OnRenderProcessRespondingCallback12+

type OnRenderProcessRespondingCallback = () => void

Defines a callback invoked when the rendering process transitions back to a normal operating state from an unresponsive state.

**System capability**: SystemCapability.Web.Webview.Core

#### OnViewportFitChangedCallback12+

type OnViewportFitChangedCallback = (viewportFit: ViewportFit) => void

Defines a callback invoked when the **viewport-fit** configuration in the web page's **<meta>** tag changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| viewportFit | [ViewportFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#viewportfit12) | Yes | Viewport type for **viewport-fit** in the web page **<meta>** tag. |

#### OnNativeEmbedVisibilityChangeCallback12+

type OnNativeEmbedVisibilityChangeCallback = (nativeEmbedVisibilityInfo: NativeEmbedVisibilityInfo) => void

Defines a callback invoked when the visibility of a same-layer tag changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| nativeEmbedVisibilityInfo | [NativeEmbedVisibilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#nativeembedvisibilityinfo12) | Yes | Visibility information about the same-layer tag. |

#### OnFullScreenEnterCallback12+

type OnFullScreenEnterCallback = (event: FullScreenEnterEvent) => void

Defines a callback invoked when the **Web** component enters full screen mode.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [FullScreenEnterEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#fullscreenenterevent12) | Yes | Callback event for the **Web** component to enter full screen mode. |

#### OnFirstMeaningfulPaintCallback12+

type OnFirstMeaningfulPaintCallback = (firstMeaningfulPaint: [FirstMeaningfulPaint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#firstmeaningfulpaint12)) => void

Defines a callback invoked when the first meaningful paint occurs on the page.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| firstMeaningfulPaint | [FirstMeaningfulPaint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#firstmeaningfulpaint12) | Yes | Information about the first meaningful paint. |

#### OnLargestContentfulPaintCallback12+

type OnLargestContentfulPaintCallback = (largestContentfulPaint: [LargestContentfulPaint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#largestcontentfulpaint12)) => void

Defines a callback invoked when the largest content paint occurs on the web page.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| largestContentfulPaint | [LargestContentfulPaint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#largestcontentfulpaint12) | Yes | Information about the largest content paint. |

#### OnNavigationEntryCommittedCallback11+

type OnNavigationEntryCommittedCallback = (loadCommittedDetails: [LoadCommittedDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#loadcommitteddetails11)) => void

Defines a callback invoked when a navigation entry is submitted.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| loadCommittedDetails | [LoadCommittedDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#loadcommitteddetails11) | Yes | Detailed information about the web page that has been submitted for redirection. |

#### OnSafeBrowsingCheckResultCallback11+

type OnSafeBrowsingCheckResultCallback = (threatType: ThreatType) => void

Defines a callback invoked by a website safe browsing check.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| threatType | [ThreatType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#threattype11) | Yes | Website threat type. |

#### OnIntelligentTrackingPreventionCallback12+

type OnIntelligentTrackingPreventionCallback = (details: IntelligentTrackingPreventionDetails) => void

Defines a callback invoked when the tracker cookie is intercepted.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| details | [IntelligentTrackingPreventionDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#intelligenttrackingpreventiondetails12) | Yes | Detailed information about intelligent tracking prevention. |

#### OnOverrideUrlLoadingCallback12+

type OnOverrideUrlLoadingCallback = (webResourceRequest: WebResourceRequest) => boolean

Defines a callback for **onOverrideUrlLoading**.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| webResourceRequest | [WebResourceRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourcerequest) | Yes | Information about the URL request. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the loading is blocked. **true** is returned if the loading is blocked; otherwise, **false** is returned. |

#### WebKeyboardCallback12+

type WebKeyboardCallback = (keyboardCallbackInfo: WebKeyboardCallbackInfo) => WebKeyboardOptions

Defines a callback to intercept the soft keyboard initiated from editable elements on a web page. This event is typically called when the **<input>** tag on the web page is clicked.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| keyboardCallbackInfo | [WebKeyboardCallbackInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#webkeyboardcallbackinfo12) | Yes | Input parameter of the callback used to intercept the soft keyboard initiated from editable elements on a web page, including [WebKeyboardController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webkeyboardcontroller) and editable element attributes. |

**Return value**

| Type | Description |
| --- | --- |
| [WebKeyboardOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#webkeyboardoptions12) | [WebKeyboardOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#webkeyboardoptions12) instance, which is used to determine which type of soft keyboard to start by the ArkWeb kernel. |

#### OnOverrideErrorPageCallback20+

type OnOverrideErrorPageCallback = (errorPageEvent: OnErrorReceiveEvent) => string

Defines a callback of **onOverrideErrorPage**. This callback is triggered when a web page fails to be loaded.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| errorPageEvent | [OnErrorReceiveEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#onerrorreceiveevent12) | Yes | Information returned when an error occurs during web page loading. |

**Return value**

| Type | Description |
| --- | --- |
| string | Base64-encoded HTML text content. |

#### MouseInfoCallback20+

type MouseInfoCallback = (event: NativeEmbedMouseInfo) => void

Defines a callback triggered when a same-layer tag is clicked using the mouse or touchpad.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [NativeEmbedMouseInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#nativeembedmouseinfo20) | Yes | Detailed information about clicking or touching and holding a same-layer tag using the mouse or touchpad. |

**Example**

For details about the sample code, see [onNativeEmbedMouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedmouseevent20).

#### OnNativeEmbedObjectParamChangeCallback21+

type OnNativeEmbedObjectParamChangeCallback = (event: NativeEmbedParamDataInfo) => void

Defines a callback triggered when the **param** element embedded in the same-layer rendered **object** tag is added, modified, or deleted.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [NativeEmbedParamDataInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#nativeembedparamdatainfo21) | Yes | Detailed information about the changes of the **param** element embedded in the **object** tag. |

**Example**

For details about the sample code, see [onNativeEmbedObjectParamChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedobjectparamchange21).

#### OnDetectBlankScreenCallback22+

type OnDetectBlankScreenCallback = (event: BlankScreenDetectionEventInfo) => void

Defines a callback triggered when a blank screen is detected.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [BlankScreenDetectionEventInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#blankscreendetectioneventinfo22) | Yes | Detailed information when a blank screen is detected. |

**Example**

For details about the sample code, see [onDetectedBlankScreen](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#ondetectedblankscreen22).

#### OnCameraCaptureStateChangeCallback23+

type OnCameraCaptureStateChangeCallback = (event: CameraCaptureStateChangeInfo) => void;

Defines a callback triggered when the camera state of the page changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [CameraCaptureStateChangeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#cameracapturestatechangeinfo23) | Yes | Original and new camera state. |

#### OnMicrophoneCaptureStateChangeCallback23+

type OnMicrophoneCaptureStateChangeCallback = (event: MicrophoneCaptureStateChangeInfo) => void;

Defines a callback triggered when the microphone state of the page changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [MicrophoneCaptureStateChangeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#microphonecapturestatechangeinfo23) | Yes | Original and new microphone state. |

#### TextSelectionChangeCallback23+

type TextSelectionChangeCallback = (selectionText: string) => void

Defines a callback triggered when the text selection changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| selectionText | string | Yes | Selected text. |

**Example**

For details about the complete sample code, see [onTextSelectionChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#ontextselectionchange23).

#### OnFirstScreenPaintCallback23+

type OnFirstScreenPaintCallback = (firstScreenPaint: FirstScreenPaint) => void

Defines a callback triggered when the first screen paint is complete.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| firstScreenPaint | [FirstScreenPaint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#firstscreenpaint23) | Yes | Details about the first screen paint. |

**Example**

For details about the complete sample code, see [onFirstScreenPaint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onfirstscreenpaint23).
