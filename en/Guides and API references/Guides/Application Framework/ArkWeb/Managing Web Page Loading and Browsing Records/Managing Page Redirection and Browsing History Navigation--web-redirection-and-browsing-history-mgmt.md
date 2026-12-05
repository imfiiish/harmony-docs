---
title: "Managing Page Redirection and Browsing History Navigation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-redirection-and-browsing-history-mgmt
fileName: web-redirection-and-browsing-history-mgmt
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Managing Web Page Loading and Browsing Records"
updated: "2026-12-02 11:49:58"
---
# Managing Page Redirection and Browsing History Navigation

To improve page access speed, history navigation allows users to switch between pages in the history using the **Forward** and **Backward** buttons. The **Web** component supports redirecting users to other pages within the app or performing cross-app redirection.

#### History Navigation

When a user clicks a web page link on the frontend page, the **Web** component automatically opens and loads the target website by default. When the current page is assigned a new loading link, the address of the accessed web page is automatically recorded. You can call [forward()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#forward) and [backward()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#backward) to browse the previous or next history record.

To obtain network resources during page loading, configure the network access permission in the **module.json5** file. For details, see [Declaring Permissions in the Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#declaring-permissions-in-the-configuration-file).

```
"requestPermissions":[
    {
      "name" : "ohos.permission.INTERNET"
    }
  ]
```

In the following example, when a user clicks the button, **backward()** is called to go back to the previous page.

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebComponent {
  webviewController: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Button('backward')
        .onClick(() => {
          if (this.webviewController.accessBackward()) {
            this.webviewController.backward();
          }
        })
      Web({ src: 'https://www.example.com/en/', controller: this.webviewController });
    }
  }
}
```

If a historical record exists, [accessBackward()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#accessbackward) will return **true**. Similarly, you can call [accessForward()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#accessforward) to check whether a next record exists. If you skip the check, [forward()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#forward) and [backward()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#backward) will not trigger any action if the user has navigated to the end of history records.

#### Page Redirection

The **Web** component provides the [onLoadIntercept()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10) API to redirect you from one page to another.

In the following example, the app home page **Index.ets** loads the frontend page **route.html**. Tapping the **Personal Center** hyperlink on the **route.html** page redirects you to the **ProfilePage.ets** page of the app.

- Code of the **Index.ets** page:
  ```
  import { webview } from '@kit.ArkWeb';
  import { router } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct WebComponent {
    webviewController: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        // Path for storing the route.html resource file: src/main/resources/rawfile
        Web({ src: $rawfile('route.html'), controller: this.webviewController })
          .onLoadIntercept((event) => {
            if (event) {
              let url: string = event.data.getRequestUrl();
              if (url.indexOf('native://') === 0) {
                // Redirect to another page.
                this.getUIContext().getRouter().pushUrl({ url: url.substring(9) });
                return true;
              }
            }
            return false;
          })
      }
    }
  }
  ```
- Code of the **route.html** page:
  ```
  <!-- route.html -->
  <!DOCTYPE html>
  <html>
  <body>
    <div>
        <a href="native://pages/ProfilePage">My Profile</a>
     </div>
  </body>
  </html>
  ```
- Code of the **ProfilePage.ets** page:
  ```
  @Entry
  @Component
  struct ProfilePage {
    @State message: string = 'Hello World';
  
    build() {
      Column() {
        Text(this.message)
          .fontSize(20)
      }
    }
  }
  ```

#### Cross-Application Redirection

The **Web** component supports redirection from one application to another.

In the following example, when a user clicks the link on the frontend page **call.html**, the user will be redirected to the dial screen of the phone app.

- Application code:
  ```
  import { webview } from '@kit.ArkWeb';
  import { call } from '@kit.TelephonyKit';
  
  @Entry
  @Component
  struct WebComponent {
    webviewController: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Web({ src: $rawfile('call.html'), controller: this.webviewController })
          .onLoadIntercept((event) => {
            if (event) {
              let url: string = event.data.getRequestUrl();
              // Check whether the link is redirecting to the dial screen of the phone app.
              if (url.indexOf('tel://') === 0) {
                // Redirect to the dial screen.
                call.makeCall(url.substring(6), (err) => {
                  if (!err) {
                    console.info('make call succeeded.');
                  } else {
                    console.error('make call fail, err is:' + JSON.stringify(err));
                  }
                });
                return true;
              }
            }
            return false;
          })
      }
    }
  }
  ```
- Code of the **call.html** page:
  ```
  <!-- call.html -->
  <!DOCTYPE html>
  <html>
  <body>
    <div>
      <a href="tel://***********">Make a call</a>
    </div>
  </body>
  </html>
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/z0PXAiN8SnSqjJANZ8DU6g/en-us_image_0000002828549511.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6566D80D7E23FA1F0892F3540C0C38BA7A2C90E695A54AC625C46CB3824DC20)
