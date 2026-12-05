---
title: "Class (DataResubmissionHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-dataresubmissionhandler
fileName: arkts-basic-components-web-dataresubmissionhandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:57:45"
---
# Class (DataResubmissionHandler)

DataResubmissionHandler is a handler class in the Web component for processing web page form data resubmission. When a web page needs to resubmit previously sent form data, the Web component provides a DataResubmissionHandler instance to the application through the onDataResubmitted event callback, allowing the application to decide whether to resubmit the form data or cancel the navigation.

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 9.
- The sample effect is subject to the actual device.

#### constructor9+

constructor()

Constructs a **DataResubmissionHandler** object.

**System capability**: SystemCapability.Web.Webview.Core

#### resend9+

resend(): void

Resends the web form data.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

```
// xxx.ets
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebComponent {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: 'www.example.com', controller: this.controller })
        .onDataResubmitted((event) => {
          console.info('onDataResubmitted');
          event.handler.resend();
        })
    }
  }
}
```

#### cancel9+

cancel(): void

Cancels the resending of web form data.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

```
// xxx.ets
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebComponent {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: 'www.example.com', controller: this.controller })
        .onDataResubmitted((event) => {
          console.info('onDataResubmitted');
          event.handler.cancel();
        })
    }
  }
}
```
