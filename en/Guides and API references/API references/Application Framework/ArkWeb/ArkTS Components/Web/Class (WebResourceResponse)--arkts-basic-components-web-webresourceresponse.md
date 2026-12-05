---
title: "Class (WebResourceResponse)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourceresponse
fileName: arkts-basic-components-web-webresourceresponse
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:48"
---
# Class (WebResourceResponse)

WebResourceResponse is a class in the Web component that represents HTTP responses and allows custom web page resource responses. In events such as onHttpErrorReceive, it provides the app with information including the status code, status code description, response header, response data, encoding, and MIME type of the server response. In resource request interception scenarios, it allows the app to customize the status code, status code description, response header, response data, encoding, MIME type, and data readiness state of the response, so that the app takes over the return content of specific resources. For sample code, see [onHttpErrorReceive event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onhttperrorreceive).

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 8.
- The sample effect is subject to the actual device.

#### constructor

constructor()

Constructor of WebResourceResponse. It is used to create an HTTP response object, commonly used for customizing response content in resource request interception scenarios.

**System capability**: SystemCapability.Web.Webview.Core

#### getReasonMessage

getReasonMessage(): string

Obtains the status code description of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Status code description of the resource response, for example, 'OK' and 'Not Found'. |

#### getResponseCode

getResponseCode(): number

Obtains the status code of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Status code of the resource response. For example, 200 indicates success and 404 indicates not found. |

#### getResponseData

getResponseData(): string

Obtains the data in the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Resource response data in HTML string format. |

#### getResponseEncoding

getResponseEncoding(): string

Obtains the encoding string of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Encoding of the resource response, for example, 'utf-8', 'gbk', and other character set encodings. |

#### getResponseHeader

getResponseHeader() : Array<Header>

Obtains the resource response header.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<[Header](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#header)> | Resource response header. |

#### getResponseMimeType

getResponseMimeType(): string

Obtains the MIME type of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Media (MIME) type of the resource response, for example, 'text/html', 'application/json', etc. |

#### getResponseDataEx13+

getResponseDataEx(): string | number | ArrayBuffer | Resource | undefined

Obtains resource response data, supporting multiple data types. Compared with getResponseData, this method supports returning various types such as number (file handle), ArrayBuffer (binary data), and Resource ($rawfile resource). It is recommended to use this method when flexible data type support is needed.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string \| number \| ArrayBuffer \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) \| undefined | An HTML string when the type is string; a file descriptor when the type is number; binary data when the type is ArrayBuffer; a **$rawfile** resource when the type is resource; or **undefined** if no data is available. |

#### getResponseIsReady13+

getResponseIsReady(): boolean

Obtains whether the response data is ready.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | **true** indicates that the response data is ready, and **false** indicates the opposite. |

#### setResponseData9+

setResponseData(data: string | number | Resource | ArrayBuffer): void

Sets the data in the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | string \| number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) \| ArrayBuffer11+ | Yes | Resource response data to be set. string indicates a string in HTML format. number indicates a file handle, which is closed by the system's Web component. Resource indicates the file resources in the application's rawfile directory (this interface does not support obtaining HSP resources based on the Resource object). ArrayBuffer indicates the raw binary data of the resource. |

#### setResponseBody

setResponseBody(data: string | number | Resource | ArrayBuffer): void

Sets the data in the resource response.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | string \| number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) \| ArrayBuffer | Yes | Resource response data to be set. string indicates a string in HTML format. number indicates a file handle, which is closed by the system's Web component. Resource indicates file resources in the application's rawfile directory (this interface supports obtaining HSP resources based on the Resource object). ArrayBuffer indicates the raw binary data of the resource. |

**Example**

```
// xxx.ets
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct Index {
  controller: webview.WebviewController = new webview.WebviewController();
  responseWeb: WebResourceResponse = new WebResourceResponse();

  build() {
    Column() {
      Web({ src: 'https://www.example.com', controller: this.controller})
        .onInterceptRequest((event) => {
          this.responseWeb.setResponseBody("<!DOCTYPE html><html><body><h1>Hello, World</h1></body></html>");
          this.responseWeb.setResponseEncoding('utf-8');
          this.responseWeb.setResponseMimeType('text/html');
          this.responseWeb.setResponseCode(200);
          this.responseWeb.setReasonMessage('OK');
          return this.responseWeb;
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

#### setResponseEncoding9+

setResponseEncoding(encoding: string): void

Sets the encoding string of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| encoding | string | Yes | Encoding of the resource response to set. The encoding format must be consistent with the actual encoding of the response data. The encoding format affects how the browser or client parses and displays the response content. |

#### setResponseMimeType9+

setResponseMimeType(mimeType: string): void

Sets the MIME type of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mimeType | string | Yes | Media (MIME) type of the resource response to set. Common MIME types include text/html (HTML document), application/json (JSON data), image/png (PNG image), etc. |

#### setReasonMessage9+

setReasonMessage(reason: string): void

Sets the status code description of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| reason | string | Yes | Status code description of the resource response to set. The status code description is a textual explanation of the status code, usually used in correspondence with the status code. For example, when the status code is 200, the description can be set to "OK", and when the status code is 404, the description can be set to "Not Found". This description is included in the HTTP response, making it easier for the client or developer to understand the response result. |

#### setResponseHeader9+

setResponseHeader(header: Array<Header>): void

Sets the resource response header.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| header | Array<[Header](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#header)> | Yes | Resource response header to set. The response header is used to pass HTTP protocol header information, for example, setting "Cache-Control" to control the caching policy, setting "Access-Control-Allow-Origin" to implement cross-origin access, and setting "Content-Type" to specify the content type. Setting the response header affects how the browser or client processes the resource. |

#### setResponseCode9+

setResponseCode(code: number): void

Sets the status code of the resource response.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| code | number | Yes | Status code of the resource response to be set. If the resource request fails or the response status is an error status, refer to [@ohos.web.netErrorList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-neterrorlist) to set the corresponding error code. Avoid setting the error code to ERR_IO_PENDING, which may cause XMLHttpRequest synchronous request blocking. |

#### setResponseIsReady9+

setResponseIsReady(IsReady: boolean): void

Sets whether the resource response data is ready.

- In the resource request interception scenario, call setResponseData, setResponseBody, setResponseEncoding, setResponseMimeType, setResponseHeader, setResponseCode, and setReasonMessage to set the response attributes first. Finally, call setResponseIsReady(true) to trigger the resource return.
- Asynchronous data scenario: call setResponseIsReady(false) first, then call setResponseData() and other setting methods after the data is ready, and finally call setResponseIsReady(true) to trigger the resource return.
- If the call sequence is not set correctly, XMLHttpRequest synchronous requests may be blocked.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| IsReady | boolean | Yes | Whether the resource response data is ready. The value **true** indicates that the resource response data is ready, and **false** indicates the opposite. If the data is provided asynchronously, this parameter must be explicitly set to **false**. If this parameter is set to an invalid value, for example, **null** or **undefined**, or is not set, the data is considered ready. |
