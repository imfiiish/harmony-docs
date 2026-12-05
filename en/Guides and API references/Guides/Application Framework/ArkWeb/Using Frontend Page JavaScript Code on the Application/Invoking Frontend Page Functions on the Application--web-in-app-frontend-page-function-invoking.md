---
title: "Invoking Frontend Page Functions on the Application"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-in-app-frontend-page-function-invoking
fileName: web-in-app-frontend-page-function-invoking
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Using Frontend Page JavaScript Code on the Application"
updated: "2026-12-02 11:49:48"
---
# Invoking Frontend Page Functions on the Application

You can call [runJavaScript()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript) and [runJavaScriptExt()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10) from the application side to invoke JavaScript functions of frontend pages.

The parameter types of [runJavaScript()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript) and [runJavaScriptExt()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10) are different. [runJavaScriptExt()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10) supports parameters of the string and array buffer types, while [runJavaScript()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript) supports only parameters of the string type.

In the following example, when a user clicks the **runJavaScript** button on the application, the **htmlTest()** API of the frontend page will be triggered.

- Frontend page code:
  ```
  <!-- index.html -->
  <!DOCTYPE html>
  <html>
  <head>
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
  </head>
  <body>
  <button type="button" onclick="callArkTS()">Click Me!</button>
  <h1 id="text">This is test information. The default font color is black. After the runJavaScript method is called, the font color is yellow. After the runJavaScriptParam method is called, the font color is green. After the runJavaScriptCodePassed method is called, the font color is red.</h1>
  <script>
      // Function with parameters.
      var param = "param: JavaScript Hello World!";
      function htmlTestParam(param) {
          document.getElementById('text').style.color = 'green';
          console.info(param);
      }
      // Function without parameters.
      function htmlTest() {
          document.getElementById('text').style.color = 'yellow';
      }
      // Click the Click Me! button to trigger callArkTS() on the frontend page to execute the code passed in by JavaScript.
      function callArkTS() {
          changeColor();
      }
  </script>
  </body>
  </html>
  ```
- Application code:
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebComponent {
    webviewController: webview.WebviewController = new webview.WebviewController();
  
    aboutToAppear() {
      // Enable web frontend page debugging.
      webview.WebviewController.setWebDebuggingAccess(true);
    }
  
    build() {
      Column() {
        Button('runJavaScriptParam')
          .onClick(() => {
            // Call the function with parameters of the frontend page.
            this.webviewController.runJavaScript('htmlTestParam(param)');
          })
        Button('runJavaScript')
          .onClick(() => {
            // Call the function without parameters of the frontend page.
            this.webviewController.runJavaScript('htmlTest()');
          })
        Button('runJavaScriptCodePassed')
          .onClick(() => {
            // Pass in code for runJavaScript.
            this.webviewController.runJavaScript(
              `function changeColor(){document.getElementById('text').style.color = 'red'}`);
          })
        Web({ src: $rawfile('index.html'), controller: this.webviewController })
      }
    }
  }
  ```
