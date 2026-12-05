---
title: "Class (ControllerHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-controllerhandler
fileName: arkts-basic-components-web-controllerhandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:57:40"
---
# Class (ControllerHandler)

ControllerHandler is a helper class provided by ArkWeb for handling the allocation of controllers for newly created Web components. When a web page requests to create a new window through methods such as window.open, and the Web component has enabled the [multiWindowAccess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#multiwindowaccess9) capability, the system provides the ControllerHandler object to the app through the [onWindowNew](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onwindownew9) event. Developers need to call its [setWebController](#setwebcontroller9) method to set a valid [WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller) object for the new window, associating the new window with the Web component actually created on the page. The web kernel blocks the render process while waiting for the setWebController call. If the app decides not to create a new window, it must call setWebController(null) to notify the web kernel; otherwise, the render process will remain blocked. Typical usage scenarios include opening a new web window in a custom dialog box, a new page, or a split screen, where the app needs to explicitly manage the URL display and security isolation of the new window.

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 9.
- The sample effect is subject to the actual device.

#### constructor9+

constructor()

Constructs a **ControllerHandler** API.

**System capability**: SystemCapability.Web.Webview.Core

#### setWebController9+

setWebController(controller: WebviewController): void

Sets the WebviewController object for the newly created Web component. If the app decides not to create a new window, this parameter must be set to null to notify the web kernel; otherwise, the render process will be blocked.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controller | [WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller) | Yes | **WebviewController** object of the **Web** component. If opening a new window is not needed, set it to **null**. |
