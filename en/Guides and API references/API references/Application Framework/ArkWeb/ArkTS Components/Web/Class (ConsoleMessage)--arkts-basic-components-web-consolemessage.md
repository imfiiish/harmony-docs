---
title: "Class (ConsoleMessage)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-consolemessage
fileName: arkts-basic-components-web-consolemessage
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:57:19"
---
# Class (ConsoleMessage)

ConsoleMessage is an object that encapsulates JavaScript console output information in the **Web** component. When a web page outputs logs through methods such as console.log(), console.warn(), and console.error(), this object is provided to the app through the onConsole event callback for monitoring and inspecting web page debug output. For sample code, see [onConsole event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onconsole).

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 8.
- The sample effect is subject to the actual device.

#### constructor(deprecated)

constructor(message: string, sourceId: string, lineNumber: number, messageLevel: MessageLevel)

Constructs a **ConsoleMessage** object.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [constructor](#constructor9) instead.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | string | Yes | Log output information of **ConsoleMessage**. |
| sourceId | string | Yes | Path and name of the web page source file. |
| lineNumber | number | Yes | Line number of **ConsoleMessage**. |
| messageLevel | [MessageLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#messagelevel) | Yes | Log level of **ConsoleMessage**. |

#### constructor9+

constructor()

Constructs a **ConsoleMessage** object.

**System capability**: SystemCapability.Web.Webview.Core

#### getLineNumber

getLineNumber(): number

Obtains the line number of the console output in the web source file.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Line number of the console output in the web source file. |

#### getMessage

getMessage(): string

Obtains the log message of the console output.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Log information output to the console. |

#### getMessageLevel

getMessageLevel(): MessageLevel

Obtains the level of this console message.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [MessageLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#messagelevel) | Level of the console message. |

#### getSourceId

getSourceId(): string

Obtains the path and file name of the web source file.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Path and file name of the web source file. |

#### getSource23+

getSource(): ConsoleMessageSource

Obtains the log source of this console message.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [ConsoleMessageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#consolemessagesource23) | Log source of the console message. |
