---
title: "Class (WebResourceError)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourceerror
fileName: arkts-basic-components-web-webresourceerror
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:45"
---
# Class (WebResourceError)

Implements the **WebResourceError** object to manage resource errors. For details about the sample code, see [onErrorReceive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onerrorreceive).

- The initial APIs of this component are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 8.
- The sample effect is subject to the actual device.

#### constructor

constructor()

Constructs a **WebResourceError** object.

**System capability**: SystemCapability.Web.Webview.Core

#### getErrorCode

getErrorCode(): number

Obtains the error code for resource loading.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Error code for resource loading. For details about the error code, see [WebNetErrorList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-neterrorlist#webneterrorlist) and HTTP status codes. |

#### getErrorInfo

getErrorInfo(): string

Obtains error information about resource loading.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Error information about resource loading. |
