---
title: "Class (SslErrorHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-sslerrorhandler
fileName: arkts-basic-components-web-sslerrorhandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:36"
---
# Class (SslErrorHandler)

SslErrorHandler is a class in the Web component for handling SSL certificate verification errors. When an SSL certificate error (such as certificate expiration, hostname mismatch, or untrusted CA) is encountered while loading a secure page, the app can obtain an SslErrorHandler instance through the onSslErrorEvent callback and decide whether to continue loading or cancel navigation. For sample code, see the [onSslErrorEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onsslerrorevent12) event.

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 9.
- The sample effect is subject to the actual device.

#### constructor9+

constructor()

Constructs a **SslErrorHandler** object.

**System capability**: SystemCapability.Web.Webview.Core

#### handleCancel9+

handleCancel(): void

Notifies the Web component to cancel this request and stops the current SSL certificate verification process.

**System capability**: SystemCapability.Web.Webview.Core

#### handleConfirm9+

handleConfirm(): void

Ignores the SSL certificate verification error and continues loading the page.

**System capability**: SystemCapability.Web.Webview.Core

#### handleCancel20+

handleCancel(abortLoading: boolean): void

Cancels this request and determines whether to stop loading based on the **abortLoading** parameter.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| abortLoading | boolean | Yes | In the SSL error page scenario, whether to stop page loading after rejecting the invalid certificate; when abortLoading is false, loading is not stopped, and when it is true, loading is stopped. |
