---
title: "Class (JsMessageExt)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-jsmessageext
fileName: arkts-apis-webview-jsmessageext
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:57:45"
---
# Class (JsMessageExt)

JsMessageExt is a data class in the ArkWeb framework used to encapsulate the result returned after executing a JavaScript script through the [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10) API. Unlike the conventional runJavaScript API, runJavaScriptExt supports richer return value types, and JsMessageExt provides a type-safe way to access these diverse return results. Developers first obtain the data type through the getType method of JsMessageExt, and then call the corresponding get method to retrieve the specific value.

JsMessageExt supports parsing of multiple JavaScript return value types: string (getString), number (getNumber), boolean (getBoolean), raw binary data (getArrayBuffer), array (getArray), and more. When the obtained data type does not match the actual stored type (for example, calling getString on a numeric type), error code 17100014 is thrown. Starting from API version 22, JsMessageExt also provides the getErrorDescription method for obtaining exception information during JavaScript execution. If the return value is of the object type, it is uniformly formatted into a description string.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 10.
- The sample effect is subject to the actual device.

#### getType10+

getType(): JsMessageType

Obtains the type of the data object. For details about the sample code, see [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [JsMessageType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#jsmessagetype10) | Data type of the result returned after the [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10) API is executed. |

#### getString10+

getString(): string

Obtains string-type data of the data object. For details about the sample code, see [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | String-type data obtained after the script of the runJavaScriptExt API is executed. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| Error Code | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getNumber10+

getNumber(): number

Obtains number-type data of the data object. For details about the sample code, see [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Numeric data obtained after the script of the runJavaScriptExt API is executed. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| Error Code | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getBoolean10+

getBoolean(): boolean

Obtains Boolean-type data of the data object. For details about the sample code, see [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Boolean data obtained after the script of the runJavaScriptExt API is executed. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| Error Code | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getArrayBuffer10+

getArrayBuffer(): ArrayBuffer

Obtains raw binary data of the data object. For details about the sample code, see [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| ArrayBuffer | Returns the raw binary data obtained after the runJavaScriptExt interface script is executed. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| Error Code | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getArray10+

getArray(): Array<string | number | boolean>

Obtains array-type data of the data object. For details about the sample code, see [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<string \| number \| boolean> | Returns the array-type data obtained after the script of the runJavaScriptExt API is executed. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| Error Code | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getErrorDescription22+

getErrorDescription(): string | null

Obtains the error information about the JavaScript execution. For details about the sample code, see [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string \| null | If an exception occurs during JavaScript script execution, or the return value is of the object type, the system formats the exception information or object into the string "Not support type: <{exception \| object}>". The string length does not exceed 2048 characters, and the excess part will be truncated. If the object contains members of the callback type, they will be automatically ignored during serialization. In all other cases, the interface returns null. |
