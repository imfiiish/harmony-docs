---
title: "Class (JsResult)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-jsresult
fileName: arkts-basic-components-web-jsresult
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:25"
---
# Class (JsResult)

JsResult is a result handling object returned by the Web component when processing JavaScript dialog box events. It is used in scenarios where developers intercept and customize the handling of dialog boxes such as window.alert, window.confirm, and window.prompt. In event callbacks such as [onAlert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onalert), [onConfirm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onconfirm), or [onPrompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onprompt9), developers can use this object to feed back the user's operation results, such as confirmation, cancellation, or input content, to the Web component, thereby controlling the subsequent behavior of the dialog box.

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 8.
- The sample effect is subject to the actual device.

#### constructor

constructor()

Constructor of JsResult. Used to handle JavaScript dialog box events.

**System capability**: SystemCapability.Web.Webview.Core

#### handleCancel

handleCancel(): void

Notifies the **Web** component of the user's cancel operation in the dialog box.

**System capability**: SystemCapability.Web.Webview.Core

#### handleConfirm

handleConfirm(): void

Notifies the **Web** component of the user's confirm operation in the dialog box.

**System capability**: SystemCapability.Web.Webview.Core

#### handlePromptConfirm9+

handlePromptConfirm(result: string): void

Notifies the Web component that the user has confirmed the dialog box operation and passes the dialog box content.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| result | string | Yes | User input in the dialog box. |
