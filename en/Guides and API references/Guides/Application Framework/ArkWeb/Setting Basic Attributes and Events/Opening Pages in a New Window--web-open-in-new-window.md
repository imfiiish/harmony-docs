---
title: "Opening Pages in a New Window"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-open-in-new-window
fileName: web-open-in-new-window
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Setting Basic Attributes and Events"
updated: "2026-12-02 11:50:00"
---
# Opening Pages in a New Window

The **Web** component provides the capability of opening pages in a new window. You can call [multiWindowAccess()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#multiwindowaccess9) to specify whether to allow a web page to be opened in a new window. When a new window is opened, the application receives the new window event of the **Web** component through the [onWindowNew()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onwindownew9) or [onWindowNewExt()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onwindownewext23) API. You need to create a window for processing the window opening request in the event callback.

- The [onWindowNewExt()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onwindownewext23) API is an enhanced version of the [onWindowNew()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onwindownew9) API. Compared with OnWindowNewEvent, OnWindowNewExtEvent adds [NavigationPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#navigationpolicy23) and [WindowFeatures](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#windowfeatures23), which are used to notify the app of how the new window is opened and its position and size information. When both APIs are used on the same Web component, only the [onWindowNewExt()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onwindownewext23) API is triggered.
- When the [allowWindowOpenMethod()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#allowwindowopenmethod10) API is set to **true**, the frontend page opens a new window by calling a JavaScript function.
- When window.open(url, name) is called on a web page to open a new window, the ArkWeb kernel searches for a bound Web component based on name. If one exists, the Web component receives the [onActivateContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onactivatecontent20) API notification so that the app can bring it to the foreground. If not, the ArkWeb kernel notifies the app to create a new window through the onWindowNew() API.
- If a new window is created in the onWindowNew() API notification and the parameter of the [ControllerHandler.setWebController()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-controllerhandler#setwebcontroller9) API is set to the WebviewController of the new Web component, the ArkWeb kernel binds name to the new Web component.
- If no new window is created in the onWindowNew() API notification, set the parameter of the [ControllerHandler.setWebController()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-controllerhandler#setwebcontroller9) API to null.

In the following local example, when a user clicks the **Open Page in New Window** button, the app receives the new window event of the Web component in the onWindowNew() API.

- The OnWindowNewEvent callback is triggered when the web page requires the user to create a new window. In this callback, the isUserTrigger parameter returns true if the event is triggered by the user, and false otherwise.

- Application code:

```
// xxx.ets
import { webview } from '@kit.ArkWeb';

// There are two Web components on the same page. When the WebComponent object opens a new window, the NewWebViewComp object is displayed.
@CustomDialog
struct NewWebViewComp {
  controller?: CustomDialogController;
  webviewController1: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: '', controller: this.webviewController1 })
        .javaScriptAccess(true)
        .multiWindowAccess(false)
        .onWindowExit(() => {
          console.info('NewWebViewComp onWindowExit');
          if (this.controller) {
            this.controller.close();
          }
        })
        .onActivateContent(() => {
          // This Web needs to be displayed in the foreground. It is recommended that the app switch the tab or window here.
          console.info('NewWebViewComp onActivateContent')
        })
    }
  }
}

@Entry
@Component
struct WebComponent {
  controller: webview.WebviewController = new webview.WebviewController();
  dialogController: CustomDialogController | null = null;

  build() {
    Column() {
      Web({ src: $rawfile('window.html'), controller: this.controller })
        .javaScriptAccess(true)
          // Enable the multi-window permission.
        .multiWindowAccess(true)
        .allowWindowOpenMethod(true)
        .onWindowNew((event) => {
          if (this.dialogController) {
            this.dialogController.close()
          }
          let popController: webview.WebviewController = new webview.WebviewController();
          // Return the WebviewController corresponding to the new window to the Web kernel.
          // If event.handler.setWebController is not called, the rendering process will be blocked.
          // If no new window is created, set the value to null when calling event.handler.setWebController to notify the Web that no new window has been created.
          event.handler.setWebController(popController);
          this.dialogController = new CustomDialogController({
            builder: NewWebViewComp({ webviewController1: popController }),
            // Set isModal to false to prevent the new window from being destroyed, so that the onActivateContent callback can be triggered.
            isModal: false
          })
          this.dialogController.open();
        })
    }
  }
}
```

- Code of the **window.html** page:
  ```
  <!DOCTYPE html>
  <html>
  <head>
      <meta name="viewport" content="width=device-width"/>
      <title>WindowEvent</title>
  </head>
  <body>
  <input type="button" value="Open Page in New Window" onclick="OpenNewWindow()">
  <script type="text/javascript">
      function OpenNewWindow()
      {
          var txt = 'Opened window';
          let openedWindow = window.open("about:blank", "", "location=no,status=no,scrollbars=no");
          openedWindow.document.write("<p>" + "<br><br>" + txt + "</p>");
          openedWindow.focus();
      }
  </script>
  </body>
  </html>
  ```

**Figure 1** Effect of opening a page in a new window

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/Pkwc9spYTxGSV6gwRCRFlQ/en-us_image_0000002828549491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=65C671BEEC234F6F47DC83F3D3E1DE92EC8C575A6373E1C010C3FDAB30EC8727)
