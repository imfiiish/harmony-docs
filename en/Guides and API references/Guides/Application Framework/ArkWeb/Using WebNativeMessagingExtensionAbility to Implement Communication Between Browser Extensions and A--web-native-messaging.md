---
title: "Using WebNativeMessagingExtensionAbility to Implement Communication Between Browser Extensions and Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-native-messaging
fileName: web-native-messaging
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb"
updated: "2026-12-02 11:49:47"
---
# Using WebNativeMessagingExtensionAbility to Implement Communication Between Browser Extensions and Applications

#### Overview

Browser extensions support exchanging messages with applications installed on the system. Applications provide services to extensions, helping extensions implement capabilities that only applications possess. A common example is a password manager: the application is responsible for storing and encrypting the developer's password information so that the browser extension can automatically fill in form fields on web pages.

Since API version 21, you can use the [WebNativeMessagingExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionability) component in applications to provide backend services for browser extensions.

The browser extension connects to WebNativeMessagingExtensionAbility through the [WebExtensions runtime API](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/runtime). The two parties communicate with each other by calling the I/O API after sharing the pipe file descriptor.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/MzTwRV8KRo6dbCiBP0vc8A/en-us_image_0000002800269580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=70FBEADC440D3116E1A096EC2524607136ABF6287B5EB66DAB49B4EBBA78FE5B)

In this topic, the connection established by a browser extension using the WebExtension API **runtime.connectNative** is referred to as a NativeMessaging connection.

NativeMessaging is provided for both application developers and browser application developers. They need to understand the operation mechanism of WebNativeMessagingExtensionAbility, but they focus on different scenarios and APIs. Application developers use the [WebNativeMessagingExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionability) component to develop related services. Browser developers use the [WebNativeMessagingExtensionManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionmanager) APIs to establish the NativeMessaging connection.

This topic outlines the key considerations for different types of developers.

#### Constraints

#### Device Constraints

For API versions 21 to 23, WebNativeMessagingExtensionAbility is supported only on 2-in-1 devices. Starting from API version 24, tablet support is added.

#### Specifications

- The WebNativeMessagingExtensionAbility component does not require permissions and can be integrated into any third-party application. However, the browser that starts the component must apply for the ACL permission (**ohos.permission.WEB_NATIVE_MESSAGING**), which is available only to browser applications.
- APIs provided by [Window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window) cannot be called in the WebNativeMessagingExtensionAbility.
- WebNativeMessagingExtensionAbility can only start the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) of the current app. It cannot start the UIAbility of other apps or other types of ExtensionAbility.
- WebNativeMessagingExtensionAbility is used only for communication between browser extensions and applications. It does not support other scenarios such as backend services.
- The app bundle name can contain only lowercase letters, digits, underscores (_), and periods (.).

#### Working Principles

#### Overall Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/-Wbwz845SZ6k-8G0HOkMhw/en-us_image_0000002800109644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C658C406A6E02594DE8F09FE7BC9E6B97CA7F06113FB6BD587D15F201504405)

- Process:

1. The browser extension calls the runtime.connectNative API to pass the application's bundle name to create a NativeMessaging connection.
2. The browser application calls the dataShare API to obtain the application's configuration information, including the name of the WebNativeMessagingExtension and the access restriction rule (whether to allow an extension to access the WebNativeMessagingExtension).
3. The browser application creates two pipes as a bidirectional channel, calls the WebNativeMessagingExtensionManager.connectNative API, starts the WebNativeMessagingExtension, creates a NativeMessaging connection, and transfers the pipe's file descriptors as parameters.
4. The application's WebNativeMessagingExtensionAbility is started, the WebNativeMessagingExtensionAbility.onConnectNative lifecycle callback is triggered, and the pipe's file descriptor is obtained.
5. The application listens for the read-end file descriptor, obtains the message instructions sent by the browser extension, and sends the message instructions back through the write-end file descriptor.
6. The application uses WebNativeMessagingExtensionContext.startAbility to start its UIAbility page.

WebNativeMessagingExtensionAbility is a single-instance independent process. If the **connectNative** API is called multiple times, only one instance is started, and the **onConnectNative** callback is triggered multiple times. Therefore, the application needs to manage multiple sessions.

#### Storing the Extension Configuration of Applications in dataShare

When integrating WebNativeMessagingExtensionAbility, the application needs to provide extension configurations for the browser application through **dataShare**. The browser application uses this configuration to determine the accessible extension and specify the name of the WebNativeMessagingExtensionAbility to be started.

The extension configuration is in JSON string format.

- abilityName: string, the name of the WebNativeMessagingExtensionAbility, used to populate the abilityName field in want. An application can have only one WebNativeMessagingExtensionAbility.
- allowed_origins: array of URLs of browser extensions that can access the WebNativeMessagingExtensionAbility. You can configure multiple URLs. Different browser extensions have different scheme protocols. For example, the HUAWEI Browser uses the chrome-extension header.

Extension configuration format:

```
{
  // Set the application bundle name.
  "name": "com.example.myapplication",
  // Description.
  "description": "Send message to native app.",
  /*
   * Name of the WebNativeMessagingExtensionAbility, which is used to fill abilityName in want. An application has only one WebNativeMessagingExtensionAbility.
   * WebNativeMessagingExtensionAbility
   */
  "abilityName": "webExtensionAbility",
  /*
   * URLs of browser extensions that are allowed to access the WebNativeMessagingExtensionAbility. Different browser extensions have different scheme protocols. HUAWEI Browser use the chrome-extension header.
   */
  "allowed_origins":[
    "chrome-extension://knldjmfmopnpolahpmmgbagdohdnhkik/"
  ]
}
```

The extension configuration is exposed to browser applications through the [dataShare configuration in module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-config#configuration-in-modulejson5). For the specific configuration method, refer to step 6 in [Implementing the WebNativeMessagingExtensionAbility (for Application Developers)](#implementing-the-webnativemessagingextensionability-for-application-developers). The URI uses a fixed format: datashareproxy://[bundleName]/browserNativeMessagingHosts. The **value** field contains the JSON string of the extension configuration described above, and the **allowList** field specifies the **appIdentifier** of the browser applications that are allowed to access this configuration.

#### Lifecycle Management of WebNativeMessagingExtensionAbility

- onConnectNative: Triggered when the browser extension calls runtime.connectNative. If WebNativeMessagingExtensionAbility is not running, calling runtime.connectNative will start WebNativeMessagingExtensionAbility and trigger this callback.
- onDisconnectNative: Triggered once when the browser extension destroys runtime.port. Each disconnection of a NativeMessaging connection triggers this callback once. When all connections are disconnected, the onDestroy callback is triggered and the WebNativeMessagingExtensionAbility is then closed.
- onDestroy: Triggered before the WebNativeMessagingExtensionAbility is destroyed. If all NativeMessaging connections are disconnected, the WebNativeMessagingExtensionAbility will be destroyed.
- stopNativeConnection: Triggered to proactively disconnect a NativeMessaging connection. If the last connection is disconnected, the WebNativeMessagingExtensionAbility will be destroyed.
- terminateSelf: Triggered to proactively exit. If this callback is invoked, all NativeMessaging connections will be destroyed.

#### Message Format and Restrictions

Format of NativeMessaging connections: Each message is serialized using JSON, encoded in UTF-8, and prefixed with a 32-bit message length (in native byte order). To protect the browser from being affected by abnormal applications, the maximum size of a single message from WebNativeMessagingExtensionAbility is 1 MB. The maximum size of a message sent to the WebNativeMessagingExtensionAbility is 64 MB.

#### Implementing the connectNative Extension (for Application Developers)

You need to configure **manifest.json** and **background.js** based on the W3C standard to implement communication.

**chrome.runtime.connectNative** or **chrome.runtime.sendNativeMessage** can be used for connection.

Configure the plugin content, send ping strings, and receive pong responses. The sample code is as follows:

Configure the **manifest.json** file.

```
{
  "name": "com.example.myapplication",
  "version": "1.0.1",
  "description": "Launch APP",
  "manifest_version": 3,
  "permissions": ["nativeMessaging", "tabs", "scripting"], // Select based on whether it is needed in the actual scenario.
  "host_permissions": ["http://*/*", "https://*/*", "ftp://*/*", "file://*/*"], // Select based on the actual scenario.
  "background": {
    "service_worker": "background.js" // Used to run the extension runtime command.
  },
  "content_scripts": [
    {
      "matches": ["http://*/*", "https://*/*", "ftp://*/*", "file://*/*"], // Select based on the actual scenario.
      "js": ["main.js"] // Used to run the extension JS command.
    }
  ],
  "action": {
    "default_popup": "index.html" // Displays the extension page.
  }
}
```

Implement the **main.js** file.

```
// Trigger the calling from HTML.
function sendMessageToNative() {
  let message = 'ping'; // Send ping.
  chrome.runtime.sendMessage({
    type: 'sendMessage',
    message: message
  }, function (response) {});
}
```

Implement the **background.js** file.

1. Use **chrome.runtime.connectNative** for connection.
  ```
  let port = null;
  // Listen for messages from main.js.
  chrome.runtime.onMessage.addListener(
    function (request, sender, sendResponse) {
      if (request.type === 'sendMessage') {
        if (port == null) {
          connectToNativeHost();
        }
        port.postMessage(request.message); // Send the message to the app.
      }
      return true; // Keep the message channel open.
  });
  function connectToNativeHost() {
    let bundleName = 'com.example.app'; // bundleName of the app corresponding to the extension.
    port = chrome.runtime.connectNative(bundleName); // Obtain the communication port based on the bundleName.
    port.onMessage.addListener(onNativeMessage); // Listen for messages from the native app.
    port.onDisconnect.addListener(onDisconnected); // Listen for disconnection.
  }
   // Triggered when a message is received from the native program.
  async function onNativeMessage(message) {
    console.info('Message received from the local app:' + JSON.stringify(message)); // The pong in the example.
  }
  // Triggered when the connection is disconnected.
  function onDisconnected() {
    port = null;
  }
  ```
2. Use **chrome.runtime.sendNativeMessage** for connection.
  ```
  function sendNativeMessage() {
    let bundleName = 'com.example.app'; // bundleName of the app corresponding to the extension.
    let nativeMessage = 'ping'; // Content to be sent from the extension to the app.
    chrome.runtime.sendNativeMessage(
      bundleName,
      {message: nativeMessage},
      function(response) {
      // Disconnect the connection after receiving a response from the application.
      console.info('sendNativeMessage received a response from the app:', JSON.stringify(response));
      }
    );
  }
  ```

#### Implementing the WebNativeMessagingExtensionAbility (for Application Developers)

To manually create a WebNativeMessagingExtensionAbility in the DevEco Studio project, perform the following steps:

1. In the **ets** directory of a module in the project, right-click and choose **New > Directory** to create a directory named **MyWebNativeMessageExtAbility**.
2. Right-click the **MyWebNativeMessageExtAbility** directory, and choose **New > ArkTS File** to create a file named **MyWebNativeMessageExtAbility.ets**.
  The directory structure is as follows:
  ```
   ├── ets
   │ ├── MyWebNativeMessageExtAbility
   │ │   ├── MyWebNativeMessageExtAbility.ets
   └
  ```
3. In the **MyWebNativeMessageExtAbility.ets** file, import the [WebNativeMessagingExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionability) module. Customize a class that inherits from WebNativeMessagingExtensionAbility and implement the lifecycle callbacks.
  ```
  import { WebNativeMessagingExtensionAbility, ConnectionInfo } from '@kit.ArkWeb';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import {buffer, util} from '@kit.ArkTS';
  import { fileIo } from '@kit.CoreFileKit';
  
  const TAG: string = '[MyWebNativeMessageExtAbility]';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  export default class MyWebNativeMessageExtAbility extends WebNativeMessagingExtensionAbility {
    // Read the message sent by the extension and reply.
    async ReadAsync(fdRead:number, fdWrite:number) : Promise<void> {
      try {
        // read
        let arrayBuffer = new ArrayBuffer(1024);
        let readLen = await fileIo.read(fdRead, arrayBuffer);
        if (readLen <= 4) {
          hilog.error(DOMAIN_NUMBER, TAG, 'read pipe length failed');
          return;
        }
        hilog.info(DOMAIN_NUMBER, TAG, 'read pipe %{public}s', buffer.from(arrayBuffer, 4, readLen - 4).toString());
  
        // write
        let strResponse : string = 'pong';
        const encoder = new util.TextEncoder('utf-8');
        const strBytes = encoder.encodeInto(strResponse);
        let bufferLen = strBytes.length;
        const lenBytes = new Uint8Array(4);
        lenBytes[0] = (bufferLen >> 0) & 0xFF;
        lenBytes[1] = (bufferLen >> 8) & 0xFF;
        lenBytes[2] = (bufferLen >> 16) & 0xFF;
        lenBytes[3] = (bufferLen >> 24) & 0xFF;
        const writeBuffer = new Uint8Array(4 + bufferLen);
        writeBuffer.set(lenBytes, 0);
        writeBuffer.set(strBytes, 4);
        let writeLen = await fileIo.write(fdWrite, writeBuffer.buffer);
        hilog.info(DOMAIN_NUMBER, TAG, 'write pipe length %{public}d', writeLen);
      } catch (err) {
        hilog.error(DOMAIN_NUMBER, TAG, 'fileIo failed, error code: ' + err.code + ' message: ' + err.message);
      }
    }
  
    onConnectNative(info: ConnectionInfo): void {
      hilog.info(DOMAIN_NUMBER, TAG,
        `onConnectNative, connectionId ${info.connectionId} caller bundle: ${info.bundleName}, extension origin: ${info.extensionOrigin}, pipe Read: ${info.fdRead}, pipe write ${info.fdWrite}  `);
      this.ReadAsync(info.fdRead, info.fdWrite)
    }
  
    onDisconnectNative(info: ConnectionInfo): void {
      hilog.info(DOMAIN_NUMBER, TAG, `onDisconnectNative, connectionId: ${info.connectionId}`);
    }
  
    onDestroy(): void {
      hilog.info(DOMAIN_NUMBER, TAG, 'onDestroy');
    }
  };
  ```
4. Register the WebNativeMessagingExtensionAbility component in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module in the project. Set **type** to **"webNativeMessaging"** and **srcEntry** to the code path of the component.
  ```
  {
    "module": {
      // ...
      "extensionAbilities": [
        {
          "name": "MyWebNativeMessageExtAbility",
          "description": "webNativeMessaging",
          "type": "webNativeMessaging",
          "exported": true,
          "srcEntry": "./ets/MyWebNativeMessageExtAbility/MyWebNativeMessageExtAbility.ets"
        }
      ]
    }
  }
  ```
5. Configure **crossAppSharedConfig** in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module of the project. The shared configuration file must be stored in the **resources/base/profile** directory of the project and referenced using the **$** symbol.
  ```
  {
    "module": {
      "crossAppSharedConfig": "$profile:shared_config"
    }
  }
  ```
6. Add the [extension configuration](#storing-the-extension-configuration-of-applications-in-datashare) to **shared_config.json**.
  ```
  {
    "crossAppSharedConfig": [
      // ...
      {
        // Fixed URI format: datashareproxy://[Bundle name]/browserNativeMessagingHosts. The browser application obtains the value from the URI, that is, the extension configuration.
        "uri": "datashareproxy://com.example.app/browserNativeMessagingHosts",
        // Extension configuration. For details about the format, see "Storing the Extension Configuration of Native Applications in dataShare". Be sure to use escape characters.
        "value": "{\"name\": \"com.example.myapplication\",\"description\": \"Send message to native app.\",\"abilityName\": \"MyWebNativeMessageExtAbility\", \"allowed_origins\":[\"chrome-extension://knldjmfmopnpolahpmmgbagdohdnhkik/\"]}",
        "allowList": [
          // appIdentifier of the application that is allowed to access. Add the appIdentifier of the browser.
          "1234567890123456789"
        ]
      }
    ]
  }
  ```

#### Implementing the WebNativeMessagingExtensionAbility (for Browser Developers)

The browser is responsible for implementing the extension runtime API, starting the WebNativeMessagingExtensionAbility, and establishing and managing NativeMessaging connections. The following permission is required: **ohos.permission.WEB_NATIVE_MESSAGING**.

1. When receiving a NativeMessaging connection creation request, the browser obtains the extension configuration of the target application through the [get20](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-datashare#get20) API, reads the name of WebNativeMessagingExtensionAbility and the list of extensions that can be accessed, and checks whether the access is allowed.
  ```
  import { dataShare } from '@kit.ArkData';
  
  interface ExtensionConfig {
    abilityName:string;
    allowed_origins:string[];
  }
  
  async function getManifestData(bundleName:string, connectExtensionOrigin:string) {
    try {
     // Call the dataShare API to obtain the extension configuration.
      const dsProxyHelper = await dataShare.createDataProxyHandle();
      const urisToGet = [`datashareproxy://${bundleName}/browserNativeMessagingHosts`];
      const config : dataShare.DataProxyConfig = {
        type: dataShare.DataProxyType.SHARED_CONFIG,
      };
      const results = await dsProxyHelper.get(urisToGet, config);
      let foundValid = false;
      for (let i = 0; i < results.length; i++) {
        try {
          const result = results[i];
          const json = result.value;
          if (typeof json !== 'string') {
            continue;
          }
          let jsonStr:string = json as string;
          let info:ExtensionConfig = JSON.parse(jsonStr);
          if (info.abilityName) {
            console.info('Native message json info is ok');
            if (!Array.isArray(info.allowed_origins)) {
              info.allowed_origins = [info.allowed_origins];
            }
            if (!info.allowed_origins.includes(connectExtensionOrigin)) {
              console.error('Origin not allowed, continue searching');
              continue;
            }
            foundValid = true;
            break;
          }
        } catch (error) {
          console.error('NativeMessage JSON parse error:', error);
        }
      }
      if (!foundValid) {
        console.error('NativeMessage JSON no valid manifest found');
      } else {
        console.info('NativeMessage allowed_origins match ok');
      }
    } catch (error) {
      console.error('Error getting config:', error);
    }
  }
  ```
2. Call [webNativeMessagingExtensionManager.connectNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionmanager#webnativemessagingextensionmanagerconnectnative) to create a NativeMessaging connection. If the WebNativeMessagingExtensionAbility is not yet running, this API starts the ExtensionAbility and triggers it.
  ```
  import { UIAbility, Want, common } from '@kit.AbilityKit';
  import { webNativeMessagingExtensionManager } from '@kit.ArkWeb'
  
  class ConnectionCallback implements webNativeMessagingExtensionManager.WebExtensionConnectionCallback {
    onConnect(connection:webNativeMessagingExtensionManager.ConnectionNativeInfo) {
      // connected
      console.info(`onConnect id ${connection.connectionId} is connected`);
    }
    onDisconnect(connection:webNativeMessagingExtensionManager.ConnectionNativeInfo) {
      // disconnect
      console.error(`onDisconnect id ${connection.connectionId} is disconnected`);
    }
    onFailed(code:webNativeMessagingExtensionManager.NmErrorCode, errMsg:string) {
      console.error(`onFailed error code is ${code}, errMsg is ${errMsg}`);
    }
  }
  
  function connectNative(abilityContext: common.UIAbilityContext, bundleName: string, abilityName: string,
    connectExtensionOrigin: string, readPipe: number, writePipe: number) : void {
    try {
      let wantInfo:Want = {
        bundleName: bundleName,
        abilityName: abilityName,
        parameters: {
          'ohos.arkweb.messageReadPipe': { 'type': 'FD', 'value': readPipe },
          'ohos.arkweb.messageWritePipe': { 'type': 'FD', 'value': writePipe },
          'ohos.arkweb.extensionOrigin': connectExtensionOrigin
        },
      };
  
      let options : ConnectionCallback = new ConnectionCallback;
      let connectId = webNativeMessagingExtensionManager.connectNative(abilityContext, wantInfo, options);
      console.info(`innerWebNativeMessageManager  connectionId : ${connectId}` );
    } catch (error) {
      console.error(`inner callback error Message: ${JSON.stringify(error)}`);
    }
  }
  ```
3. Call [webNativeMessagingExtensionManager.disconnectNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-web-webnativemessagingextensionmanager#webnativemessagingextensionmanagerdisconnectnative) to destroy the NativeMessaging connection.
  ```
  import { webNativeMessagingExtensionManager } from '@kit.ArkWeb'
  
  function disconnectNative(connectId: number) : void {
    console.info(`NativeMessageDisconnect start connectionId is ${connectId}`);
    webNativeMessagingExtensionManager.disconnectNative(connectId);
  }
  ```
