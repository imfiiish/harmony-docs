---
title: "Class (VerifyPinHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-verifypinhandler
fileName: arkts-basic-components-web-verifypinhandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:38"
---
# Class (VerifyPinHandler)

VerifyPinHandler is a class in the Web component that handles PIN code verification requests. It is used to enhance app security in scenarios requiring identity authentication on web pages (such as secure payment, sensitive operation confirmation, etc.). When user PIN authentication is required, this handler is provided to the app through the onVerifyPin event callback, allowing the app to respond to the PIN verification result, effectively preventing unauthorized access and protecting user privacy. For sample code, see [onVerifyPin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onverifypin22).

- This component is supported since API version 22. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 22.
- The sample effect is subject to the actual device.

#### constructor

constructor()

A constructor used to create a **VerifyPinHandler** instance.

**System capability**: SystemCapability.Web.Webview.Core

#### confirm

confirm(result: PinVerifyResult): void

Notifies the Web component of the PIN authentication result. The app calls this method to return the PIN verification result to the Web component, which then continues the subsequent authentication process based on the result. If the verification is successful, the Web component allows access to protected content; if the verification fails, the Web component denies access and may prompt the user to retry.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| result | [PinVerifyResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#pinverifyresult22) | Yes | PIN code verification result. Success indicates that the Web component will allow subsequent page operations; failure may cause page navigation or content loading to be blocked. |
