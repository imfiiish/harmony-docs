---
title: "Class (WebKeyboardController)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webkeyboardcontroller
fileName: arkts-basic-components-web-webkeyboardcontroller
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:43"
---
# Class (WebKeyboardController)

WebKeyboardController is a controller class provided by ArkWeb for controlling the custom keyboard behavior of the Web component. When an input field on a web page needs to display a keyboard, developers can intercept the mounting of the system default keyboard through the [onInterceptKeyboardAttach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptkeyboardattach12) event, and use WebKeyboardController to perform operations such as inserting characters, forward/backward deletion, sending function keys like Enter, and closing the custom keyboard on the currently focused web input field. This class is suitable for apps that need to implement custom secure keyboards, emoji keyboards, handwriting keyboards, or business-specific input panels for web scenarios, enabling developers to fully take over the keyboard input logic of web input fields.

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 12.
- The sample effect is subject to the actual device.

#### constructor12+

constructor()

Constructs a **WebKeyboardController** API.

**System capability**: SystemCapability.Web.Webview.Core

#### insertText12+

insertText(text: string): void

Inserts characters into the **Web** component text box.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Inserts text at the current cursor position in the web input box. If selected text exists, it is replaced with this text; triggers an input event; the cursor moves to the end of the inserted text. |

#### deleteForward12+

deleteForward(length: number): void

Deletes a specified length of characters before the cursor.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| length | number | Yes | Deletes a specified length of characters before the cursor. Value range: [-2147483648, 2147483647]. When the parameter value is greater than the character length, all characters before the cursor are deleted by default. When the parameter value is negative, no deletion is performed. |

#### deleteBackward12+

deleteBackward(length: number): void

Deletes a specified length of characters after the cursor.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| length | number | Yes | Number of characters to delete after the cursor. Value range: [-2147483648, 2147483647]. If the parameter value is greater than the character length, all characters after the cursor are deleted by default. If the parameter value is negative, no deletion is performed. |

#### sendFunctionKey12+

sendFunctionKey(key: number): void

Inserts a function key. Currently, only the Enter key type is supported. For details about the value, see [EnterKeyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod#enterkeytype10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| key | number | Yes | Type of the function key. Only the Enter key is supported. |

#### close12+

close(): void

Closes this custom keyboard.

**System capability**: SystemCapability.Web.Webview.Core
