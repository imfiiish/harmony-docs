---
title: "Interface (BackForwardList)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-backforwardlist
fileName: arkts-apis-webview-backforwardlist
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:59:01"
---
# Interface (BackForwardList)

BackForwardList is an interface in the ArkWeb framework for accessing the browsing history list of a Web component. It is obtained through the [getBackForwardEntries](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#getbackforwardentries) method. This interface provides read-only access to the page navigation history. Developers can obtain basic information about the current history list (the current index and the total number of history entries), as well as detailed information about a specific history item by index.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 9.
- The sample effect is subject to the actual device.

#### Module to Import

```
import { webview } from '@kit.ArkWeb';
```

#### Attributes

**System capability**: SystemCapability.Web.Webview.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| currentIndex | number | No | No | Index of the current page in the backforward list. |
| size | number | No | No | Number of history entries in the history list. Up to 50 entries are saved, and when exceeded, the earliest entries are overwritten. |

#### getItemAtIndex

getItemAtIndex(index: number): HistoryItem

Obtains the information of the history item at the specified index in the history list. A BackForwardList instance must be obtained first through the [getBackForwardEntries](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#getbackforwardentries) method.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the history item in the backforward list. |

**Returns**

| Type | Description |
| --- | --- |
| [HistoryItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-i#historyitem) | History item. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| Error Code | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

**Example**

```
// xxx.ets
import { webview } from '@kit.ArkWeb';
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';

@Entry
@Component
struct WebComponent {
  controller: webview.WebviewController = new webview.WebviewController();
  @State icon: image.PixelMap | undefined = undefined;

  build() {
    Column() {
      Button('getBackForwardEntries')
        .onClick(() => {
          try {
            let list = this.controller.getBackForwardEntries();
            let historyItem = list.getItemAtIndex(list.currentIndex);
            console.info("HistoryItem: " + JSON.stringify(historyItem));
            this.icon = historyItem.icon;
          } catch (error) {
            console.error(`ErrorCode: ${(error as BusinessError).code}, Message: ${(error as BusinessError).message}`);
          }
        })
      Web({ src: 'www.example.com', controller: this.controller })
    }
  }
}
```
