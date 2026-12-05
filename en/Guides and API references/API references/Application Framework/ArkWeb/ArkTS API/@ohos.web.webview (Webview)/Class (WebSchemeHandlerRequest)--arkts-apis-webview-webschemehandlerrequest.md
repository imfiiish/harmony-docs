---
title: "Class (WebSchemeHandlerRequest)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandlerrequest
fileName: arkts-apis-webview-webschemehandlerrequest
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:58:52"
---
# Class (WebSchemeHandlerRequest)

The WebSchemeHandlerRequest class defines a wrapper object for resource requests intercepted through WebSchemeHandler. When a developer registers a custom protocol handler (WebSchemeHandler), the Web kernel creates a WebSchemeHandlerRequest instance and passes it to the callback method upon intercepting a request matching the protocol. This object provides the following request information query methods: getting request header information, request URL, request method, source URL, determining whether it is a main frame request, whether it is associated with a user gesture, getting the request body stream, resource type, and the frame URL that triggered the request, so as to determine whether to intercept the request and construct a corresponding response.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- The sample effect is subject to the actual device.

#### getHeader12+

getHeader(): Array<WebHeader>

Obtains the information about the resource request header.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<[WebHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-i#webheader)> | Information about the resource request header. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### getRequestUrl12+

getRequestUrl(): string

Obtains the URL of the resource request.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | URL of the resource request. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### getRequestMethod12+

getRequestMethod(): string

Obtains the request method.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Request method. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### getReferrer12+

getReferrer(): string

Obtains the referrer.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Obtained referrer. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### isMainFrame12+

isMainFrame(): boolean

Checks whether the resource request is from the main frame.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the resource request is for the main frame. The value **true** indicates the resource request is for the main frame, and **false** indicates otherwise. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### hasGesture12+

hasGesture(): boolean

Checks whether the resource request is associated with a gesture (for example, a tap).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | true if the resource request is associated with a gesture (such as a tap); false otherwise. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### getHttpBodyStream12+

getHttpBodyStream(): WebHttpBodyStream | null

Obtains the **WebHttpBodyStream** instance in this resource request.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [WebHttpBodyStream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webhttpbodystream) \| null | **WebHttpBodyStream** instance in the resource request. If there is no **WebHttpBodyStream** instance, **null** is returned. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### getRequestResourceType12+

getRequestResourceType(): WebResourceType

Obtains the resource type of this resource request.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [WebResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#webresourcetype12) | Resource type of the resource request. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).

#### getFrameUrl12+

getFrameUrl(): string

Obtains the URL of the frame that triggers this request.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | URL of the frame that triggers the request. |

**Example**

For the complete sample code, see [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12).
