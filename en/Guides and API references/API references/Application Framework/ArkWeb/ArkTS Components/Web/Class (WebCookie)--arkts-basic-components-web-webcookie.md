---
title: "Class (WebCookie)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webcookie
fileName: arkts-basic-components-web-webcookie
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:42"
---
# Class (WebCookie)

Manages behavior of cookies in **Web** components. All **Web** components in an application share a **WebCookie**. You can use the **getCookieManager** API in **controller** to obtain the **WebCookie** for subsequent cookie management.

- This component is supported since API version 8. For new content in later versions, the version at which the content is introduced is marked separately with a superscript.
- This class is supported since API version 8.
- This API is supported since API version 8 and no longer maintained since API version 23. You are advised to use [WebCookieManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webcookiemanager) instead.
- The sample effect is subject to the actual running on a real device.

#### constructor(deprecated)

constructor()

Constructs a **WebCookie** object.

This API is supported since API version 8 and deprecated since API version 23. No API is provided for substitute.

**System capability**: SystemCapability.Web.Webview.Core

#### setCookie(deprecated)

setCookie()

Sets the cookie. This API returns the result synchronously. **true** is returned if the operation is successful; otherwise, **false** is returned.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [setCookie](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webcookiemanager#setcookiedeprecated) instead.

**System capability**: SystemCapability.Web.Webview.Core

#### saveCookie(deprecated)

saveCookie()

Saves the cookies in the memory to the drive. This API returns the result synchronously.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [saveCookieAsync9+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webcookiemanager#savecookieasync) instead.

**System capability**: SystemCapability.Web.Webview.Core
