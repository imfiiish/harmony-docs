---
title: "Class (HttpAuthHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-httpauthhandler
fileName: arkts-basic-components-web-httpauthhandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:16"
---
# Class (HttpAuthHandler)

HttpAuthHandler is a handler class used by the Web component to process HTTP authentication requests. When the server returns 401 Unauthorized to request authentication, the Web component obtains an HttpAuthHandler instance through the onHttpAuthRequest event callback, and the app decides whether to provide authentication credentials. For sample code, see [onHttpAuthRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onhttpauthrequest9).

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 9.
- The sample effect is subject to the actual device.

#### constructor9+

constructor()

Constructs an **HttpAuthHandler**.

**System capability**: SystemCapability.Web.Webview.Core

#### cancel9+

cancel(): void

Cancels HTTP authentication as requested by the user.

**System capability**: SystemCapability.Web.Webview.Core

#### confirm9+

confirm(userName: string, password: string): boolean

Performs HTTP authentication with the user name and password provided by the user.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userName | string | Yes | HTTP authentication user name. It is recommended to pass a non-empty string. |
| password | string | Yes | HTTP authentication password. It is recommended to pass a non-empty string. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | The return value only indicates the API call status, not the authentication result. true indicates that the call is successful, and false indicates that the call fails. |

#### isHttpAuthInfoSaved9+

isHttpAuthInfoSaved(): boolean

Checks whether the credentials stored for the current host are applicable. The credentials are not applicable if they have been rejected by the server in the current request.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns true when the stored credentials are applicable, and returns false otherwise. |
