---
title: "Using the AgentExtensionAbility Component to Implement Agent Services"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/agent-extension-ability
fileName: agent-extension-ability
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Ark Intelligent Development Framework Development Guide > On-Device A2A Framework Development Guide > Develop On-Device Agents"
updated: "2026-12-02 11:51:21"
---
# Using the AgentExtensionAbility Component to Implement Agent Services

#### Overview

In cross-app collaboration scenarios, developers often need to call agent services provided by other apps from system apps, but the lack of a standardized communication mechanism leads to high integration costs and complex security authentication. Starting from API version 24, developers can use the [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) component to provide agent services. System apps can connect to the [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) component implemented by other apps and use the corresponding agent services. Using this component reduces cross-app integration costs, ensures communication security, and supports real-time interaction through a bidirectional data channel.

In this document, the connected [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) is referred to as the server, and the component that connects to the [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) is referred to as the client.

#### Implementing the AgentExtensionAbility Component

Manually create an [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) in the DevEco Studio project. The specific steps are as follows:

1. In the ets directory of the project module, right-click and choose **New > Directory**, then create a new directory named agentextability.
2. In the AgentExtAbility directory, right-click and choose **New > ArkTS File**, then create a new file named AgentExtAbility.ets.
  ```
  ├── ets
  │ ├── agentextability
  │ │   ├── AgentExtAbility.ets
  ```
3. In the AgentExtAbility.ets file, add the import module for [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability), and define a custom class AgentExtAbility that inherits from [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) and implements the lifecycle callbacks.
  ```
  import { common, AgentExtensionAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  export default class AgentExtAbility extends AgentExtensionAbility {
    private comProxy: common.AgentHostProxy | null = null;
    // Create the AgentExtensionAbility.
    onCreate(want: Want) {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
    }
  
    // Connect.
    onConnect(want: Want, proxy: common.AgentHostProxy) {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onConnect');
      this.comProxy = proxy;
    }
  
    // Disconnect.
    onDisconnect(want: Want, proxy: common.AgentHostProxy) {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDisconnect');
      this.comProxy = null;
    }
    // Receive data.
    onData(proxy: common.AgentHostProxy, data: string) {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onData');
      try {
        let replyData = 'reply message';
        proxy.sendData(replyData);
      } catch (err) {
        let code = (err as BusinessError).code;
        let msg = (err as BusinessError).message;
        console.error(`sendData failed, err code: ${code}, err msg: ${msg}.`);
      }
    }
    // Perform authentication.
    onAuth(proxy: common.AgentHostProxy, handshakeData: string) {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onAuth');
      try {
        // Handle the authentication logic.
        let authResult = 'auth success';
        proxy.authorize(authResult);
      } catch (err) {
        let code = (err as BusinessError).code;
        let msg = (err as BusinessError).message;
        console.error(`sendData failed, err code: ${code}, err msg: ${msg}.`);
      }
    }
    // Destroy.
    onDestroy() {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDestroy');
    }
  }
  ```
4. Register the AgentExtensionAbility in the [module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the project module. Set the type tag to "agent", and use the srcEntry tag to specify the code path of the current ExtensionAbility component.
  ```
  {
    "module": {
      "extensionAbilities": [
        {
          "name": "AgentExtAbility",
          "icon": "$media:icon",
          "description": "agent",
          "type": "agent",
          "exported": true,
          "srcEntry": "./ets/agentextability/AgentExtAbility.ets",
          "metadata": [
            {
              "name": "ohos.extension.agent",
              "resource": "$profile:agent_config",
            }
          ]
        }
      ]
    }
  }
  ```
5. Create an agent_config.json file in the resources/base/profile/ directory of the project module, and then configure the [AgentCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agentcard) information in it. For detailed steps, see [Agent Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/agent-extension-configuration).

#### Sending and Receiving Data Using the AgentExtensionAbility Component

An app can receive data passed by the client and the [AgentHostProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agenthostproxy) object in the [onData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability#ondata) method of the server-side AgentExtensionAbility component. It can also send data to the client by calling the [sendData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agenthostproxy#senddata) method of the [AgentHostProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agenthostproxy) object.

```
import { common, AgentExtensionAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

export default class AgentExtAbility extends AgentExtensionAbility {
  // ...
  // Receive data.
  onData(proxy: common.AgentHostProxy, data: string) {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onData');
    try {
      let replyData = 'reply message';
      proxy.sendData(replyData);
    } catch (err) {
      let code = (err as BusinessError).code;
      let msg = (err as BusinessError).message;
      console.error(`sendData failed, err code: ${code}, err msg: ${msg}.`);
    }
  }
  // ...
}
```

#### Using the AgentExtensionAbility Component to Receive and Send Security Authentication Requests

An app can receive a client's security authentication request and the [AgentHostProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agenthostproxy) object in the [onAuth()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability#onauth) method of the server-side AgentExtensionAbility component, and can send a security authentication request to the client through the [authorize()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agenthostproxy#authorize) method of [AgentHostProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agenthostproxy).

```
import { common, AgentExtensionAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

export default class AgentExtAbility extends AgentExtensionAbility {
  // ...
  // Perform authentication.
  onAuth(proxy: common.AgentHostProxy, handshakeData: string) {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onAuth');
    try {
      // Handle the authentication logic.
      let authResult = 'auth success';
      proxy.authorize(authResult);
    } catch (err) {
      let code = (err as BusinessError).code;
      let msg = (err as BusinessError).message;
      console.error(`sendData failed, err code: ${code}, err msg: ${msg}.`);
    }
  }
  // ...
}
```
