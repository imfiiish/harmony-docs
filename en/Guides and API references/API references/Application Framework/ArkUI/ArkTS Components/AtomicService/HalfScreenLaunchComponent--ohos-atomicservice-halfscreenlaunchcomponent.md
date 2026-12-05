---
title: "HalfScreenLaunchComponent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-halfscreenlaunchcomponent
fileName: ohos-atomicservice-halfscreenlaunchcomponent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > AtomicService"
updated: "2026-12-02 11:57:31"
---
# HalfScreenLaunchComponent

**HalfScreenLaunchComponent** is a component designed for launching atomic services in half screen. If the invoked application (the one being launched) grants the invoker the authorization to run the atomic service in an embedded manner, the invoker can operate the atomic service in half-screen embedded mode. If authorization is not provided, the invoker will launch the atomic service in a pop-up manner.

This component is supported since API version 18. Updates will be marked with a superscript to indicate their earliest API version.

To implement an embeddable atomic service, make sure it inherits from [EmbeddableUIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddableuiability). This ensures that it functions properly.

#### Modules to Import

```
import { HalfScreenLaunchComponent } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are not supported.

#### HalfScreenLaunchComponent

HalfScreenLaunchComponent({ content: Callback<void>, appId: string, options?: AtomicServiceOptions, onError?: ErrorCallback, onTerminated?: Callback<TerminationInfo> })

**Decorator**: @Component

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| content | Callback<void> | Yes | @BuilderParam | Content displayed in the component. **Atomic service API**: This API can be used in atomic services since API version 18. |
| appId | string | Yes | - | Application ID for the atomic service. **Atomic service API**: This API can be used in atomic services since API version 18. |
| options | [AtomicServiceOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-atomicserviceoptions) | No | - | Parameters for starting the atomic service. The default value is empty. **Atomic service API**: This API can be used in atomic services since API version 18. |
| onError | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | No | - | Invoked when an error occurs during the running of the atomic service. **Atomic service API**: This API can be used in atomic services since API version 18. |
| onTerminated | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[TerminationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#terminationinfo)> | No | - | Callback used to return the result of the atomic service. The input parameter is of type **TerminationInfo**. **Atomic service API**: This API can be used in atomic services since API version 18. |
| onReceive20+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<Record<string, Object>> | No | - | Callback triggered when the embedded atomic service is launched through [@ohos.window (Window)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window) API calls. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### Example

This example demonstrates how to start a top-up service in embedded mode.

```
import { HalfScreenLaunchComponent } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  appId: string = "576****************"; // Application ID of the atomic service.

  build() {
    Column() {
      HalfScreenLaunchComponent({
        appId: this.appId,
        options: {},
        onTerminated:  (info:TerminationInfo)=> {
          console.info('onTerminated info = '+ info.want);
        },
        onError: (err) => {
          console.error(" onError code: " + err.code + ", message: ", err.message);
        },
        onReceive: (data) => {
          console.info("onReceive, data: " + data['ohos.atomicService.window']);
        }
      }) {
        Column() {
          Image($r('app.media.app_icon'))
          Text('Start top-up')
        }.width("80vp").height("80vp").margin({bottom:30})
      } // Pass content through the trailing closure.
    }
  }

}
```
