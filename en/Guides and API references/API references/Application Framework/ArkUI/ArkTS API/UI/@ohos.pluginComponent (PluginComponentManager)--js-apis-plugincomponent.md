---
title: "@ohos.pluginComponent (PluginComponentManager)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-plugincomponent
fileName: js-apis-plugincomponent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:43"
---
# @ohos.pluginComponent (PluginComponentManager)

The **PluginComponentManager** module provides APIs for the **PluginComponent** user to request components and data and send component templates and data.

The communication process of the plug-in component is shown in the following figure.

```
sequenceDiagram
    participant User as Component user
    participant Provider as Component provider

    rect rgb(235, 245, 255)
        Note over User, Provider: Push communication (proactively pushed by the provider)
        Provider->>User: push(PushParameters)
        Note right of Provider: Carries **name**, **data**, and **extraData**
        User->>User: Triggered by **on('push')**
        Note left of User: Receives **template**, **data**, and **extraData**
    end

    rect rgb(255, 245, 235)
        Note over User, Provider: Request communication (proactively requested by the user)
        User->>Provider: request(RequestParameters)
        Note left of User: Carries **name** and **data**
        Provider->>Provider: Triggered by **on('request')**
        Note right of Provider: Returns RequestEventResult (**template**, **data**, and **extraData**)
        Provider-->>User: Returns the request result.
        User->>User: Triggered by **request**
        Note left of User: Receives **componentTemplate**, **data**, and **extraData**
    end
```

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { pluginComponentManager } from '@kit.ArkUI';
```

#### PluginComponentTemplate

Describes the **PluginComponent** template parameters.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| source | string | No | No | Component template name. |
| ability | string | No | No | Bundle name of the provider ability. |

#### pluginComponentManager

Implements a plugin component manager, which provides management capabilities such as requesting, pushing, and event listening for plug-in components.

#### KVObject

type KVObject = { [key: string]: number | string | boolean | [] | KVObject }

Stores information in the form of key-value pairs, conforming to the JSON format.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| [key: string] | number \| string \| boolean \| [] \| [KVObject](#kvobject) | No | Key-value pair. **number**: numeric value type. **string**: string value type. The value can be an empty string. **boolean**: boolean value type. **[]**: empty array value. [KVObject](#kvobject): KVObject value type. |

#### PushParameters

Defines the parameters required when using the **pluginComponentManager.push** API.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-want) | No | No | Ability information of the component user. |
| name | string | No | No | Component name. |
| data | [KVObject](#kvobject) | No | No | Component data stored in key-value pairs, used to transfer service data to the component user. The key and value types are defined by the service. |
| extraData | [KVObject](#kvobject) | No | No | Extra data stored in key-value pairs, used to transfer additional service information. The key and value types are defined by the service. |
| jsonPath | string | No | Yes | Path of the [external.json](#about-the-externaljson-file) file that stores the template path. This parameter is passed when the template needs to be loaded directly through an external configuration file instead of being sent through Push communication. When **jsonPath** is not empty, Push communication is not triggered, and the template path is read directly from **external.json** for loading. When this parameter is not passed or is empty, Push communication is triggered to push the component and data to the component user. |

#### RequestParameters

Defines the parameters required when using the **pluginComponentManager.request** API.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-want) | No | No | Ability information of the component provider. |
| name | string | No | No | Name of the requested component. |
| data | [KVObject](#kvobject) | No | No | Component data stored in key-value pairs, used to transfer service data to the component provider. The key and value types are defined by the service. |
| jsonPath | string | No | Yes | Path to the [external.json](#about-the-externaljson-file) file that stores the template path. This parameter is passed when the template needs to be loaded directly from an external configuration file instead of being obtained through Request communication. When **jsonPath** is not empty, Request communication is not triggered and the template path is read directly from **external.json**. When this parameter is not passed or is empty, Request communication is triggered to request the template from the component provider. |

#### RequestCallbackParameters

Provides the result returned after the **pluginComponentManager.request** API is called.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| componentTemplate | [PluginComponentTemplate](#plugincomponenttemplate) | No | No | Component template. |
| data | [KVObject](#kvobject) | No | No | Component data stored in key-value pairs. The key and value types are defined by the service. |
| extraData | [KVObject](#kvobject) | No | No | Extra data. |

#### RequestEventResult

Provides the data type used to respond to a request event after the request listener is registered.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| template | string | No | Yes | Component template. This is an optional parameter. If not provided, it is not included in the return result by default. Set this parameter when the component template information needs to be returned; it can be omitted when the template is not required. |
| data | [KVObject](#kvobject) | No | Yes | Component data stored in key-value pairs, used to transfer service data when responding to a request. The key and value types are defined by the service. This is an optional parameter. If not provided, it is not included in the return result by default. |
| extraData | [KVObject](#kvobject) | No | Yes | Extra data passed in the request event. This is an optional parameter. If not provided, it is not included in the return result by default. |

#### OnPushEventCallback

type OnPushEventCallback = (source: Want, template: PluginComponentTemplate, data: KVObject, extraData: KVObject) => void

Registers the listener for the push event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| source | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-want) | Yes | Information about the push request sender. |
| template | [PluginComponentTemplate](#plugincomponenttemplate) | Yes | Component template. |
| data | [KVObject](#kvobject) | Yes | Data content transmitted in the push event, stored in key-value pairs. The key and value types are defined by the service. |
| extraData | [KVObject](#kvobject) | Yes | Extra data transmitted in the push event, stored in key-value pairs. The key and value types are defined by the service. |

**Example**

```
import { pluginComponentManager, PluginComponentTemplate } from '@kit.ArkUI';
import { Want } from '@kit.AbilityKit';

const onPushListener = (source: Want, template: PluginComponentTemplate, data: pluginComponentManager.KVObject, extraData: pluginComponentManager.KVObject) => {
  console.info("onPushListener template.source=" + template.source);
  console.info("onPushListener source=" + JSON.stringify(source));
  console.info("onPushListener template=" + JSON.stringify(template));
  console.info("onPushListener data=" + JSON.stringify(data));
  console.info("onPushListener extraData=" + JSON.stringify(extraData));
};
```

#### OnRequestEventCallback

type OnRequestEventCallback = (source: Want, name: string, data: KVObject) => RequestEventResult

Registers the listener for the request event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| source | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-want) | Yes | Information about the request sender. |
| name | string | Yes | Name of the requested component. |
| data | [KVObject](#kvobject) | Yes | Data content transmitted in the request event, stored in key-value pairs. The key and value types are defined by the service. |

**Return value**

| Type | Description |
| --- | --- |
| [RequestEventResult](#requesteventresult) | Data type for responding to a request event after the request listener is registered. |

**Example**

```
import { pluginComponentManager } from '@kit.ArkUI';
import { Want } from '@kit.AbilityKit';

const onRequestListener = (source: Want, name: string, data: pluginComponentManager.KVObject) => {
  console.info("onRequestListener");
  console.info("onRequestListener source=" + JSON.stringify(source));
  console.info("onRequestListener name=" + name);
  console.info("onRequestListener data=" + JSON.stringify(data));
  // Build the return data for the Request event callback, specifying the component template path and carrying the request data back to the requester.
  let returnData: Record<string, string | pluginComponentManager.KVObject> = {
    "template": "ets/pages/plugin.js",
    "data": data,
  }
  return returnData;
}
```

#### pluginComponentManager.push

push(param: PushParameters , callback: AsyncCallback<void>): void

Pushes the component and data to the component user. This API is applicable to scenarios where the provider needs to proactively notify the user to refresh the display after data is updated.

Cooperation method: The user must first call [on('push', callback)](#plugincomponentmanageron) to register a push event listener before receiving the components and data pushed through this API. If the user does not register the listener, the pushed data cannot be received.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| param | [PushParameters](#pushparameters) | Yes | Detailed parameters for pushing the component. |
| callback | AsyncCallback<void> | Yes | Asynchronous callback used to return the result. |

**Example**

```
import { pluginComponentManager } from '@kit.ArkUI';

pluginComponentManager.push(
  {
    want: {
      bundleName: "com.example.provider",
      abilityName: "com.example.provider.MainAbility",
    },
    name: "plugintemplate",
    data: {
      "key_1": "plugin component test",
      "key_2": 34234,
    },
    extraData: {
      "extra_str": "this is push event",
    },
    jsonPath: "",
  },
  (err) => {
    if (err) {
      console.error(`push_callback: err.code = ${err.code}, err.message = ${err.message}`);
      return;
    }
    console.info("push_callback: push ok!");
  }
)
```

#### pluginComponentManager.request

request(param: RequestParameters, callback: AsyncCallback<RequestCallbackParameters>): void

Requests the component from the component provider. This API is applicable to scenarios where the user needs to obtain the provider's components and data on demand.

Cooperation method: The provider must first call [on('request', callback)](#plugincomponentmanageron) to register a request event listener before receiving the request initiated by the user through this API and returning data. If the provider does not register the listener, the request cannot be responded to.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| param | [RequestParameters](#requestparameters) | Yes | Details about the component template request. |
| callback | AsyncCallback<[RequestCallbackParameters](#requestcallbackparameters)> | Yes | Asynchronous callback for this request, used to return the data obtained from the request through the parameter of the callback. |

**Example**

```
import { pluginComponentManager } from '@kit.ArkUI';

pluginComponentManager.request(
  {
    want: {
      bundleName: "com.example.provider",
      abilityName: "com.example.provider.MainAbility",
    },
    name: "plugintemplate",
    data: {
      "key_1": "plugin component test",
      "key_2": 1111111,
    },
    jsonPath: "",
  },
  (err, data) => {
    if (err) {
      console.error(`request_callback: err.code = ${err.code}, err.message = ${err.message}`);
      return;
    }
    console.info("request_callback: componentTemplate.ability=" + data.componentTemplate.ability);
    console.info("request_callback: componentTemplate.source=" + data.componentTemplate.source);
    console.info("request_callback: data=" + JSON.stringify(data.data));
    console.info("request_callback: extraData=" + JSON.stringify(data.extraData));
  }
)
```

#### pluginComponentManager.on

on(eventType: string, callback: OnPushEventCallback | OnRequestEventCallback): void

Listens for events of the request type and returns the requested data, or listens for events of the push type and receives the data pushed by the provider.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| eventType | string | Yes | Event type to listen for. The options are as follows: **"push"**: The component provider proactively pushes data to the user. **"request"**: The component user proactively requests data from the provider. |
| callback | [OnPushEventCallback](#onpusheventcallback) \| [OnRequestEventCallback](#onrequesteventcallback) | Yes | Callback used to return the result. The type is [OnPushEventCallback](#onpusheventcallback) for the push event and [OnRequestEventCallback](#onrequesteventcallback) for the request event. |

**Example**

```
import { pluginComponentManager, PluginComponentTemplate } from '@kit.ArkUI';
import { Want } from '@kit.AbilityKit';

const onPushListener = (source:Want, template:PluginComponentTemplate, data:pluginComponentManager.KVObject, extraData:pluginComponentManager.KVObject) => {
  console.info("onPushListener template.source=" + template.source);
  console.info("onPushListener source=" + JSON.stringify(source));
  console.info("onPushListener template=" + JSON.stringify(template));
  console.info("onPushListener data=" + JSON.stringify(data));
  console.info("onPushListener extraData=" + JSON.stringify(extraData));
}
const onRequestListener = (source:Want, name:string, data:pluginComponentManager.KVObject) => {
  console.info("onRequestListener");
  console.info("onRequestListener source=" + JSON.stringify(source));
  console.info("onRequestListener name=" + name);
  console.info("onRequestListener data=" + JSON.stringify(data));
  let returnData: Record<string, string | pluginComponentManager.KVObject> = { "template": "ets/pages/plugin.js", "data": data };
  return returnData;
}
pluginComponentManager.on("push", onPushListener);
pluginComponentManager.on("request", onRequestListener);
```

#### About the external.json File

The **external.json** file is created by developers. It stores component names and template paths in key-value pairs. The component name is used as the keyword, and the corresponding template path is used as the value.

**Example**

```
{
  "PluginProviderExample": "ets/pages/PluginProviderExample.js",
  "plugintemplate2": "ets/pages/plugintemplate2.js"
}
```
