---
title: "Class (WebMessageExt)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageext
fileName: arkts-apis-webview-webmessageext
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:58:50"
---
# Class (WebMessageExt)

WebMessageExt is an extended data object used for receiving and sending in the [WebMessagePort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport) interface. It supports multiple data types: string (STRING), number (NUMBER), boolean (BOOLEAN), binary data (ARRAY_BUFFER), array (ARRAY), and error object (ERROR). This class provides a structured data carrier for cross-language message communication between the ArkTS side and the HTML5 side. It sets and gets the data type through setType/getType, and then reads and writes specific data through the corresponding setter/getter methods.

WebMessageExt is used together with WebMessagePort: WebMessagePort is responsible for establishing the message channel and sending and receiving messages, while WebMessageExt serves as the message payload transferred between different language runtimes. When using the extended interfaces [postMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#postmessageeventext10)/[onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10), the message carrier is the WebMessageExt object.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 10.
- The sample effect is subject to the actual device.

#### getType10+

getType(): WebMessageType

Obtains the type of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [WebMessageType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#webmessagetype10) | Enumerates the data types supported by the [WebMessagePort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport) API. |

#### getString10+

getString(): string

Obtains string-type data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Data of the string type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getNumber10+

getNumber(): number

Obtains number-type data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Data of the number type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getBoolean10+

getBoolean(): boolean

Obtains Boolean-type data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Data of the Boolean type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getArrayBuffer10+

getArrayBuffer(): ArrayBuffer

Obtains raw binary data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| ArrayBuffer | Raw binary data. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getArray10+

getArray(): Array<string | number | boolean>

Obtains array-type data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<string \| number \| boolean> | Data of the array type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### getError10+

getError(): Error

Obtains the error-object-type data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Error | Data of the error object type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |

#### setType10+

setType(type: WebMessageType): void

Sets the type for the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [WebMessageType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#webmessagetype10) | Yes | Enumerates the data types supported by the [WebMessagePort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport) API. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

#### setString10+

setString(message: string): void

Sets the string-type data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | string | Yes | String type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

#### setNumber10+

setNumber(message: number): void

Sets the number-type data of the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | number | Yes | Data of the number type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

#### setBoolean10+

setBoolean(message: boolean): void

Sets the Boolean-type data for the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | boolean | Yes | Data of the Boolean type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

#### setArrayBuffer10+

setArrayBuffer(message: ArrayBuffer): void

Sets the raw binary data for the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | ArrayBuffer | Yes | Raw binary data. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

#### setArray10+

setArray(message: Array<string | number | boolean>): void

Sets the array-type data for the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | Array<string \| number \| boolean> | Yes | Data of the array type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

#### setError10+

setError(message: Error): void

Sets the error-object-type data for the data object. For details about the sample code, see [onMessageEventExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#onmessageeventext10).

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | Error | Yes | Data of the error object type. |

**Error codes**

For details about the error codes, see [Webview Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-webview) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 17100014 | The type and value of the message do not match. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |
