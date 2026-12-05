---
title: "Establishing a Data Channel Between the Application and the Frontend Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-app-page-data-channel
fileName: web-app-page-data-channel
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Using Frontend Page JavaScript Code on the Application"
updated: "2026-12-02 11:49:58"
---
# Establishing a Data Channel Between the Application and the Frontend Page

The [createWebMessagePorts()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#createwebmessageports) API allows you to create message ports to implement communication between the application and frontend page.

In the following example, createWebMessagePorts() is used to create two message ports on the application, and [postMessage()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#postmessage) is used to forward one of the message ports to the frontend page so that the application and frontend page can exchange messages with each other. After the port is used or before the WebView object is destroyed, the [close()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webmessageport#close) API is called to disable the port.

- Application code:
  ```
  import { webview } from '@kit.ArkWeb';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
    ports: webview.WebMessagePort[] = [];
    @State sendFromEts: string = 'Send this message from ets to HTML';
    @State receivedFromHtml: string = 'Display received message send from HTML';
  
    build() {
      Column() {
        // Display the content received from the HTML side.
        Text(this.receivedFromHtml);
        // Send the content in the text box to the HTML side.
        TextInput({ placeholder: 'Send this message from ets to HTML' })
          .onChange((value: string) => {
            this.sendFromEts = value;
          })
  
        // The following can be called in the onPageEnd lifecycle callback.
        Button('postMessage')
          .onClick(() => {
            try {
              // 1. Create two message ports.
              this.ports = this.controller.createWebMessagePorts();
              if (this.ports && this.ports[0] && this.ports[1]) {
                // 2. Register a callback for the message port (for example, port 1) on the application.
                this.ports[1].onMessageEvent((result: webview.WebMessage) => {
                  let msg = 'Got msg from HTML:';
                  if (typeof (result) === 'string') {
                    console.info(`received string message from html5, string is: ${result}`);
                    msg = msg + result;
                  } else if (typeof (result) === 'object') {
                    if (result instanceof ArrayBuffer) {
                      console.info(`received arraybuffer from html5, length is: ${result.byteLength}`);
                      msg = msg + 'length is ' + result.byteLength;
                    } else {
                      console.info('not support');
                    }
                  } else {
                    console.info('not support');
                  }
                  this.receivedFromHtml = msg;
                })
                // 3. Send the other message port (for example, port 0) to the HTML side, which then saves the message port.
                this.controller.postMessage('__init_port__', [this.ports[0]], '*');
              } else {
                console.error(`ports is null, Please initialize first`);
              }
            } catch (error) {
              console.error(
                `ErrorCode: ${(error as BusinessError).code},  Message: ${(error as BusinessError).message}`);
            }
          })
  
        // 4. Use the message port on the application to send messages to the message port that has been sent to the HTML side.
        Button('SendDataToHTML')
          .onClick(() => {
            try {
              if (this.ports && this.ports[1]) {
                this.ports[1].postMessageEvent(this.sendFromEts);
              } else {
                console.error(`ports is null, Please initialize first`);
              }
            } catch (error) {
              console.error(
                `ErrorCode: ${(error as BusinessError).code},  Message: ${(error as BusinessError).message}`);
            }
          })
  
        // 5. Close the port.
        Button('closePort')
        .onClick(() => {
          try {
            if (this.ports && this.ports.length == 2) {
              this.ports[0].close();
              this.ports = [];
            } else {
              console.error(`ports is null, not need close`);
            }
          } catch (error) {
            console.error(
              `ErrorCode: ${(error as BusinessError).code},  Message: ${(error as BusinessError).message}`);
          }
        })
        Web({ src: $rawfile('index.html'), controller: this.controller })
      }
    }
  }
  ```
- Frontend page code:
  ```
  <!--index.html-->
  <!DOCTYPE html>
  <html>
  <head>
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>WebView Message Port Demo</title>
  </head>
  <body>
      <h1>WebView Message Port Demo</h1>
      <div>
          <input type="button" value="SendToEts" onclick="PostMsgToEts(msgFromJS.value);"/><br/>
          <input id="msgFromJS" type="text" value="send this message from HTML to ets"/><br/>
      </div>
      <p class="output">display received message send from ets</p>
  </body>
  <script>
  var h5Port;
  var output = document.querySelector('.output');
  window.addEventListener('message', function (event) {
      if (event.data === '__init_port__') {
          if (event.ports[0] !== null) {
              h5Port = event.ports[0]; // 1. Save the port number sent from the application side.
              h5Port.onmessage = function (event) {
                // 2. Receive messages sent from the eTS side.
                var msg = 'Got message from ets:';
                var result = event.data;
                if (typeof(result) === 'string') {
                  console.info(`received string message from ets, string is: ${result}`);
                  msg = msg + result;
                } else if (typeof(result) === 'object') {
                  if (result instanceof ArrayBuffer) {
                    console.info(`received arraybuffer from ets, length is: ${result.byteLength}`);
                    msg = msg + 'length is ' + result.byteLength;
                  } else {
                    console.info('not support');
                  }
                } else {
                  console.info('not support');
                }
                output.innerHTML = msg;
              }
          }
      }
  })
  
  // 3. Use h5Port to send messages to the application side.
  function PostMsgToEts(data) {
      if (h5Port) {
        h5Port.postMessage(data);
      } else {
        console.error('h5Port is null, Please initialize first');
      }
  }
  </script>
  </html>
  ```

#### FAQs

#### What should I do if the application cannot receive messages sent by the HTML5 page?

Check whether the data type is correct. **WebMessage** supports the string and ArrayBuffer types.

To pass the object type, use the **JSON.stringify** method to convert it to the string type. Example:

```
  function PostMsgToEts(data) {
      if (h5Port) {
        let obj = {name:'exampleName',id:10}
        h5Port.postMessage(JSON.stringify(obj));
      } else {
        console.error('h5Port is null. Please initialize it first.');
      }
  }
```

#### Which is executed first, onControllerAttached or javaScriptOnDocumentStart?

[javaScriptOnDocumentStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#javascriptondocumentstart11) is executed after [onControllerAttached](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oncontrollerattached10).
