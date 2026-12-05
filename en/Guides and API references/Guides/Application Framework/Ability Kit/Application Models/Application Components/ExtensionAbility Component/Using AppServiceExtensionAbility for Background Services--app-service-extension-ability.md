---
title: "Using AppServiceExtensionAbility for Background Services"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-service-extension-ability
fileName: app-service-extension-ability
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components > ExtensionAbility Component"
updated: "2026-12-02 11:51:29"
---
# Using AppServiceExtensionAbility for Background Services

#### Overview

Starting from API version 20, you can use the [AppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability) component to provide background services for your application. Other third-party applications can obtain the services by starting or connecting to this component.

For example, data loss prevention (DLP) software deployed by an enterprise needs to run without a UI for a long time, continuously monitor file operations and network traffic, and intercept violations. You can use the AppServiceExtensionAbility component to implement its core background monitoring service.

In this document, the AppServiceExtensionAbility component that is started or connected is referred to as the server, and the application component (currently only UIAbility is supported) that starts or connects to the AppServiceExtensionAbility component is referred to as the client.

#### Constraints

#### Device Limitations

The AppServiceExtensionAbility takes effect only on 2-in-1 devices.

#### Specification Limitations

- To integrate an AppServiceExtensionAbility, applications must request the ACL permission (ohos.permission.SUPPORT_APP_SERVICE_EXTENSION). This ACL permission is available only for enterprise applications.
- For the restrictions on AppServiceExtensionAbility API calls, see the constraints in [@ohos.app.ability.AppServiceExtensionAbility (Application Background Service Extension Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability).

#### Working Principles

Developers can start the AppServiceExtensionAbility component in [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) by starting ([startAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startappserviceextensionability20)) or connecting ([connectAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#connectappserviceextensionability20)).

- Starting: To call startAppServiceExtensionAbility(), the client must be the application to which the AppServiceExtensionAbility belongs, or an application listed in the AppServiceExtensionAbility's trustlist (by configuring the appIdentifierAllowList property under the extensionAbilities tag).
- Connecting: To call connectAppServiceExtensionAbility(), the client must be the application to which the AppServiceExtensionAbility belongs, or an application listed in the AppServiceExtensionAbility's trustlist (by configuring the appIdentifierAllowList property under the extensionAbilities tag), if the AppServiceExtensionAbility instance is not started. If the instance is already started, there are no such restrictions.

The table below illustrates several scenarios for starting and connecting.

If **Is Client Trusted** is **Yes**, the client belongs to the server's application or is configured in the server's **appIdentifierAllowList**. If it is set to **No**, the client does not belong to the server's application and is not in the server's **appIdentifierAllowList**.

| Client Action | Server Status | Is Client Trusted | Result Description |
| --- | --- | --- | --- |
| startAppServiceExtensionAbility | Not started | Yes | Success. The server is started via **start**, and its status changes to **Started**. |
| startAppServiceExtensionAbility | Not started | No | Failure. The client is not in the trustlist and cannot start the service. |
| startAppServiceExtensionAbility | Started | Yes | Success. The server is already started; the **start** operation returns success directly. |
| startAppServiceExtensionAbility | Started | No | Failure. The client is not in the trustlist and cannot start the service. |
| connectAppServiceExtensionAbility | Not started | Yes | Success. The server is started via **connect**, and a connection is established. |
| connectAppServiceExtensionAbility | Not started | No | Failure. The client is not in the trustlist and cannot connect to the server. |
| connectAppServiceExtensionAbility | Started | Yes | Success. The server is already started; a connection is established directly. |
| connectAppServiceExtensionAbility | Started | No | Success. The server is already started; a connection is established directly. |

#### Implementing a Background Service

To manually create an AppServiceExtensionAbility in the DevEco Studio project, perform the following steps:

1. In the **ets** directory of a module in the project, right-click and choose **New > Directory** to create a directory named **myappserviceextability**.
2. Right-click the **myappserviceextability** directory, and choose **New > ArkTS File** to create a file named **MyAppServiceExtAbility.ets**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/7sPtL4KxQgCcmxa3uNqnTQ/en-us_image_0000002800108636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3F2ECE74A805EE302772622D39164F61783DF688A709ED77A92D0980760D936)
  The directory structure is as follows:
  ```
  ├── ets
  │ ├── myappserviceextability
  │ │   ├── MyAppServiceExtAbility.ets
  └
  ```
3. In the **MyAppServiceExtAbility.ets** file, import the [AppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability) module. Customize a class that inherits from AppServiceExtensionAbility and implement the lifecycle callbacks.
  ```
  import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
  import { rpc } from '@kit.IPCKit';
  // ···
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = '[MyAppServiceExtAbility]';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  class StubTest extends rpc.RemoteObject {
    constructor(des: string) {
      super(des);
    }
  
    onRemoteMessageRequest(code: number,
      data: rpc.MessageSequence,
      reply: rpc.MessageSequence,
      options: rpc.MessageOption): boolean | Promise<boolean> {
      // Process messages sent by the client.
      return true;
    }
  }
  
  export default class MyAppServiceExtAbility extends AppServiceExtensionAbility {
    onCreate(want: Want): void {
      let appServiceExtensionContext = this.context;
      hilog.info(DOMAIN_NUMBER, TAG, `onCreate, want: ${want.abilityName}`);
      // ···
    }
  
    onRequest(want: Want, startId: number): void {
      hilog.info(DOMAIN_NUMBER, TAG, `onRequest, want: ${want.abilityName}`);
    }
  
    onConnect(want: Want): rpc.RemoteObject {
      hilog.info(DOMAIN_NUMBER, TAG, `onConnect, want: ${want.abilityName}`);
      return new StubTest('test');
    }
  
    onDisconnect(want: Want): void {
      hilog.info(DOMAIN_NUMBER, TAG, `onDisconnect, want: ${want.abilityName}`);
    }
  
    onDestroy(): void {
      hilog.info(DOMAIN_NUMBER, TAG, 'onDestroy');
    }
  };
  ```
4. Register the AppServiceExtensionAbility in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module in the project. Set **type** to **"appService"** and **srcEntry** to the code path of the AppServiceExtensionAbility component.
  ```
  {
    "module": {
      // ...
      "extensionAbilities": [
        // ...
        {
          "name": "MyAppServiceExtAbility",
          "description": "appService",
          "type": "appService",
          "exported": true,
          "srcEntry": "./ets/myappserviceextability/MyAppServiceExtAbility.ets",
          "appIdentifierAllowList": [
            // Fill in the list of clients that are allowed to start this background service in appIdentifiers.
          ]
        }
      ]
    }
  }
  ```

#### Starting a Background Service

An application uses [startAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startappserviceextensionability20) to start a background service. The [onRequest()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability#onrequest) callback is invoked, through which the background service receives the [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) object passed by the caller. After the background service is started, its lifecycle is independent of the client. In other words, even if the client is destroyed, the background service remains alive. Therefore, the background service must be stopped by calling [terminateSelf()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-appserviceextensioncontext#terminateself) when its work is complete. Alternatively, another component can call [stopAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#stopappserviceextensionability20) to stop the background service.

When the AppServiceExtensionAbility is started by means of starting and has no active connections, its process may be suspended. For details, see [Introduction to Background Tasks Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/background-task-overview).

- Start a new [AppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability) in an application. For details about how to obtain the context, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  const TAG: string = '[StartAppServiceExt]';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  @Entry
  @Component
  struct StartAppServiceExt {
    build() {
      Column() {
      // ···
        List({ initialIndex: 0 }) {
          ListItem() {
            Row() {
              // ···
            }
          // ···
            .onClick(() => {
              let context = this.getUIContext().getHostContext() as common.UIAbilityContext; // UIAbilityContext
              let want: Want = {
                deviceId: '',
                bundleName: 'com.samples.appserviceextensionability',
                abilityName: 'MyAppServiceExtAbility'
              };
              context.startAppServiceExtensionAbility(want).then(() => {
                hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in starting AppServiceExtensionAbility.');
                // The background service is started.
                this.getUIContext().getPromptAction().showToast({
                  message: 'SuccessfullyStartBackendService'
                });
              }).catch((err: BusinessError) => {
                hilog.error(DOMAIN_NUMBER, TAG,
                  `Failed to start AppServiceExtensionAbility. Code is ${err.code}, message is ${err.message}`);
              });
            })
          }
  
          // ···
        }
      // ···
      }
  
      // ···
    }
  }
  ```
- Stop the [AppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability) in the application.
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  const TAG: string = '[StopAppServiceExt]';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  @Entry
  @Component
  struct StopAppServiceExt {
    build() {
      Column() {
      // ···
        List({ initialIndex: 0 }) {
          ListItem() {
            Row() {
              // ···
            }
          // ···
            .onClick(() => {
              let context = this.getUIContext().getHostContext() as common.UIAbilityContext; // UIAbilityContext
              let want: Want = {
                deviceId: '',
                bundleName: 'com.samples.appserviceextensionability',
                abilityName: 'MyAppServiceExtAbility'
              };
              context.stopAppServiceExtensionAbility(want).then(() => {
                hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in stopping AppServiceExtensionAbility.');
                this.getUIContext().getPromptAction().showToast({
                  message: 'SuccessfullyStoppedAStartedBackendService'
                });
              }).catch((err: BusinessError) => {
                hilog.error(DOMAIN_NUMBER, TAG,
                  `Failed to stop AppServiceExtensionAbility. Code is ${err.code}, message is ${err.message}`);
              });
            })
          }
  
          // ···
        }
  
      // ···
      }
  
      // ···
    }
  }
  ```
- Enable the [AppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability) to stop itself.
  ```
  import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
  // ···
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = '[MyAppServiceExtAbility]';
  // ···
  
  export default class MyAppServiceExtAbility extends AppServiceExtensionAbility {
    onCreate(want: Want): void {
      // ···
      // Execute the service logic.
      this.context.terminateSelf().then(() => {
        hilog.info(0x0000, TAG, '----------- terminateSelf succeed -----------');
      }).catch((error: BusinessError) => {
        hilog.error(0x0000, TAG, `terminateSelf failed, error.code: ${error.code}, error.message: ${error.message}`);
      });
    }
  
  // ···
  };
  ```

#### Connecting to a Background Service

#### Connecting to an AppServiceExtensionAbility

The client can connect to a background service (specified in the Want object) through [connectAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#connectappserviceextensionability20). The [onConnect()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability#onconnect) callback is invoked, through which the background service receives the [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) object passed by the client.

The server-side AppServiceExtensionAbility component returns an [IRemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#iremoteobject) to the client via the [onConnect()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-connectoptions#onconnect) method in [ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-connectoptions) during its own **onConnect()** callback. Through this IRemoteObject, you can define communication interfaces for RPC interaction between the client and server. Multiple clients can simultaneously connect to the same background service. After a client finishes the interaction, it must call [disconnectAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#disconnectappserviceextensionability20) to disconnect from the service. If all clients connected to a background service are disconnected, the system destroys the service.

- Call [connectAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#connectappserviceextensionability20) to establish a connection to a background service. For details about how to obtain the context, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { rpc } from '@kit.IPCKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = '[ConnectAppServiceExt]';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  let connectionId: number;
  let want: Want = {
    deviceId: '',
    bundleName: 'com.samples.appserviceextensionability',
    abilityName: 'MyAppServiceExtAbility'
  };
  
  let options: common.ConnectOptions = {
    onConnect(elementName, remote: rpc.IRemoteObject): void {
      hilog.info(DOMAIN_NUMBER, TAG, 'onConnect callback');
      if (remote === null) {
        hilog.info(DOMAIN_NUMBER, TAG, `onConnect remote is null`);
        return;
      }
      // Use remote for communication.
    },
    onDisconnect(elementName): void {
      hilog.info(DOMAIN_NUMBER, TAG, 'onDisconnect callback');
    },
    onFailed(code: number): void {
      hilog.info(DOMAIN_NUMBER, TAG, 'onFailed callback', JSON.stringify(code));
    }
  };
  
  @Entry
  @Component
  struct ConnectAppServiceExt {
    build() {
      Column() {
      // ···
        List({ initialIndex: 0 }) {
          ListItem() {
            Row() {
              // ···
            }
          // ···
            .onClick(() => {
              let context = this.getUIContext().getHostContext() as common.UIAbilityContext; // UIAbilityContext
              // Save the connection ID, which will be used when the background service is disconnected.
              connectionId = context.connectAppServiceExtensionAbility(want, options);
              // The background service is connected.
              this.getUIContext().getPromptAction().showToast({
                message: 'SuccessfullyConnectBackendService'
              });
              hilog.info(DOMAIN_NUMBER, TAG, `connectionId is : ${connectionId}`);
            })
          }
  
          // ···
        }
  
      // ···
      }
  
      // ···
    }
  }
  ```
- Use [disconnectAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#disconnectappserviceextensionability20) to disconnect from the background service.
  ```
  import { common } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  const TAG: string = '[DisConnectAppServiceExt]';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  let connectionId: number;
  
  @Entry
  @Component
  struct DisConnectAppServiceExt {
    build() {
      Column() {
      // ···
        List({ initialIndex: 0 }) {
          ListItem() {
            Row() {
              // ···
            }
          // ···
            .onClick(() => {
              let context = this.getUIContext().getHostContext() as common.UIAbilityContext; // UIAbilityContext
              // connectionId is returned when connectServiceExtensionAbility is called and needs to be manually maintained.
              context.disconnectAppServiceExtensionAbility(connectionId).then(() => {
                hilog.info(DOMAIN_NUMBER, TAG, 'disconnectAppServiceExtensionAbility success');
                // The background service is disconnected.
                this.getUIContext().getPromptAction().showToast({
                  message: 'SuccessfullyDisconnectBackendService'
                });
              }).catch((error: BusinessError) => {
                hilog.error(DOMAIN_NUMBER, TAG, 'disconnectAppServiceExtensionAbility failed');
              });
            })
          }
  
          // ···
        }
  
      // ···
      }
  
      // ···
    }
  }
  ```

#### Communication Between the Client and Server

After obtaining the [rpc.IRemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#iremoteobject) from the [onConnect()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-connectoptions#onconnect) lifecycle callback, the client can communicate with the server.

**Client**: Call [sendMessageRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#sendmessagerequest9) to send messages to the server.

```
import { common, Want } from '@kit.AbilityKit';
import { rpc } from '@kit.IPCKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

const TAG: string = '[ClientServerExt]';
const DOMAIN_NUMBER: number = 0xFF00;
const REQUEST_CODE = 1;
let connectionId: number;
let want: Want = {
  deviceId: '',
  bundleName: 'com.samples.appserviceextensionability',
  abilityName: 'MyAppServiceExtAbility'
};
let options: common.ConnectOptions = {
  onConnect(elementName, remote): void {
    hilog.info(DOMAIN_NUMBER, TAG, 'onConnect callback');
    if (remote === null) {
      hilog.info(DOMAIN_NUMBER, TAG, `onConnect remote is null`);
      return;
    }
    let option = new rpc.MessageOption();
    let data = new rpc.MessageSequence();
    let reply = new rpc.MessageSequence();

    try {
         // Write request data.
         data.writeInt(1);
         data.writeInt(2);
       } catch (error) {
         let e: BusinessError = error as BusinessError;
         hilog.error(DOMAIN_NUMBER, TAG, 'errorCode ' + e.code);
         hilog.error(DOMAIN_NUMBER, TAG, 'errorMessage ' + e.message);
       }

    remote.sendMessageRequest(REQUEST_CODE, data, reply, option).then((ret: rpc.RequestResult) => {
      if (ret.errCode === 0) {
        hilog.info(DOMAIN_NUMBER, TAG, `sendRequest got result`);
        let sum = ret.reply.readInt();
        hilog.info(DOMAIN_NUMBER, TAG, `sendRequest success, sum:${sum}`);
      } else {
        hilog.error(DOMAIN_NUMBER, TAG, `sendRequest failed`);
      }
    }).catch((error: BusinessError) => {
      hilog.error(DOMAIN_NUMBER, TAG, `sendRequest failed, ${JSON.stringify(error)}`);
    });
  },
  onDisconnect(elementName): void {
    hilog.info(DOMAIN_NUMBER, TAG, 'onDisconnect callback');
  },
  onFailed(code): void {
    hilog.info(DOMAIN_NUMBER, TAG, 'onFailed callback');
  }
};

// Call the code related to connectAppServiceExtensionAbility.

@Entry
@Component
struct ClientServerExt {
  build() {
    Column() {
      // ...
      List({ initialIndex: 0 }) {
        ListItem() {
          Row() {
            // ...
          }
          // ...
          .onClick(() => {
            let context = this.getUIContext().getHostContext() as common.UIAbilityContext; // UIAbilityContext
            connectionId = context.connectAppServiceExtensionAbility(want, options);
            hilog.info(DOMAIN_NUMBER, TAG, `connectionId is : ${connectionId}`);
          })
        }
      }
      // ...
    }
  }
}
```

**Server**: Call [onRemoteMessageRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#onremotemessagerequest9) to receive the messages sent by the client.

```
import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
import { rpc } from '@kit.IPCKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

const TAG: string = '[MyAppServiceExtAbility]';
const DOMAIN_NUMBER: number = 0xFF00;

// You need to implement APIs in this class.
class Stub extends rpc.RemoteObject {
  onRemoteMessageRequest(code: number,
    data: rpc.MessageSequence,
    reply: rpc.MessageSequence,
    options: rpc.MessageOption): boolean | Promise<boolean> {
    try {
         hilog.info(DOMAIN_NUMBER, TAG, 'onRemoteMessageRequest');
         let sum = data.readInt() + data.readInt();
         reply.writeInt(sum);
       } catch (error) {
         let e: BusinessError = error as BusinessError;
         hilog.error(DOMAIN_NUMBER, TAG, 'errorCode ' + e.code);
         hilog.error(DOMAIN_NUMBER, TAG, 'errorMessage ' + e.message);
       }
    return true;
  }
}

// Server implementation.
export default class MyAppServiceExtAbility extends AppServiceExtensionAbility {
  onCreate(want: Want): void {
    hilog.info(DOMAIN_NUMBER, TAG, 'MyAppServiceExtAbility onCreate');
  }

  onDestroy(): void {
    hilog.info(DOMAIN_NUMBER, TAG, 'MyAppServiceExtAbility onDestroy');
  }

  onConnect(want: Want): rpc.RemoteObject {
    hilog.info(DOMAIN_NUMBER, TAG, 'MyAppServiceExtAbility onConnect');
    return new Stub('test');
  }

  onDisconnect(): void {
    hilog.info(DOMAIN_NUMBER, TAG, 'MyAppServiceExtAbility onDisconnect');
  }
}
```

#### Client Identity Verification by the Server

If your AppServiceExtensionAbility provides sensitive operations, verify the client's identity with one of the following approaches.

**Verifying the Client Identity Based on callerTokenId**

Call [getCallingTokenId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#getcallingtokenid8) to obtain the token ID of the client, and then call [verifyAccessTokenSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#verifyaccesstokensync9) to check whether the client has the required permission. Currently, the system does not support permission customization. Therefore, only [system-defined permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permissions) can be verified. The sample code is as follows:

```
import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
import { abilityAccessCtrl, bundleManager } from '@kit.AbilityKit';
import { rpc } from '@kit.IPCKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

const TAG: string = '[AppServiceExtImpl]';
const DOMAIN_NUMBER: number = 0xFF00;

// You need to implement APIs in this class.

class Stub extends rpc.RemoteObject {
  onRemoteMessageRequest(
    code: number,
    data: rpc.MessageSequence,
    reply: rpc.MessageSequence,
    options: rpc.MessageOption): boolean | Promise<boolean> {
    // Implement service logic.
    hilog.info(DOMAIN_NUMBER, TAG, `onRemoteMessageRequest: ${data}`);
    let callerUid = rpc.IPCSkeleton.getCallingUid();
    bundleManager.getBundleNameByUid(callerUid).then((callerBundleName) => {
      hilog.info(DOMAIN_NUMBER, TAG, 'getBundleNameByUid: ' + callerBundleName);
      // Identify the bundle name of the client.
      if (callerBundleName !== 'com.samples.stagemodelabilitydevelop') { // The verification fails.
        hilog.info(DOMAIN_NUMBER, TAG, 'The caller bundle is not in trustlist, reject');
        return;
      }
      // The verification is successful, and service logic is executed normally.
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN_NUMBER, TAG, 'getBundleNameByUid failed: ' + err.message);
    });

    let callerTokenId = rpc.IPCSkeleton.getCallingTokenId();
    let accessManager = abilityAccessCtrl.createAtManager();
    // The permission to be verified varies depending on the service requirements. ohos.permission.GET_BUNDLE_INFO_PRIVILEGED is only an example.
    let grantStatus = accessManager.verifyAccessTokenSync(callerTokenId, 'ohos.permission.GET_BUNDLE_INFO_PRIVILEGED');
    if (grantStatus === abilityAccessCtrl.GrantStatus.PERMISSION_DENIED) {
      hilog.error(DOMAIN_NUMBER, TAG, 'PERMISSION_DENIED');
      return false;
    }
    hilog.info(DOMAIN_NUMBER, TAG, 'verify access token success.');
    return true;
  }
}

export default class MyAppServiceExtAbility extends AppServiceExtensionAbility {
  onConnect(want: Want): rpc.RemoteObject {
    return new Stub('test');
  }
  // Other lifecycle states.
}
```
