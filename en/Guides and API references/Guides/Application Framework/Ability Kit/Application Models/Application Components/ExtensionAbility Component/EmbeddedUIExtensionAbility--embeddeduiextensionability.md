---
title: "EmbeddedUIExtensionAbility"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/embeddeduiextensionability
fileName: embeddeduiextensionability
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components > ExtensionAbility Component"
updated: "2026-12-02 11:51:20"
---
# EmbeddedUIExtensionAbility

#### Overview

[EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability) is an [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability) component of the EMBEDDED_UI type. It provides the capability of embedded UIs across processes.

The EmbeddedUIExtensionAbility must be used together with the [EmbeddedComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component). Specifically, with the EmbeddedComponent, you can embed the UI provided by the EmbeddedUIExtensionAbility into a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) of the same application. The EmbeddedUIExtensionAbility runs in a separate process, handling the layout and rendering of its pages independently. It does not share data with the UIAbility, making it suitable for modular development scenarios where process isolation is required.

In the example below, the UIAbility runs in the main process and contains multiple EmbeddedComponents. Each EmbeddedComponent corresponds to an EmbeddedUIExtensionAbility. Multiple EmbeddedUIExtensionAbilities can be used to implement different modules in an office suite, such as documents, spreadsheets, and presentations.

**Figure 1** Diagram of EmbeddedUIExtensionAbility

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/ba5VCizHQnaXDHvgQ-W0-g/en-us_image_0000002800268574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=982F2D44EA172CA0EB0D3D2E7782D24BE534EDB23E3A1D776EDFA4C63234F9CC)

#### Constraints

The EmbeddedUIExtensionAbility and EmbeddedComponent are only supported on devices with multi-process configurations, such as 2-in-1 devices and tablets.

#### Lifecycle

The [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability) class provides the **onCreate**, **onSessionCreate**, **onSessionDestroy**, **onForeground**, **onBackground**, and **onDestroy** lifecycle callbacks. You must override them as required. The following lifecycle callbacks inherit from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

- onCreate: called to initialize the service logic when an EmbeddedUIExtensionAbility is created.
- onSessionCreate: called when a UIExtensionContentSession instance is created for the EmbeddedUIExtensionAbility.
- onSessionDestroy: called when a UIExtensionContentSession instance is destroyed for the EmbeddedUIExtensionAbility.
- onForeground: called when the EmbeddedUIExtensionAbility is switched from the background to the foreground.
- onBackground: called when the EmbeddedUIExtensionAbility is switched from the foreground to the background.
- onDestroy: called to clear resources when the EmbeddedUIExtensionAbility is destroyed.

The **EmbeddedComponent** can be used only in the UIAbility, and the EmbeddedUIExtensionAbility to start must belong to the same application as the UIAbility.

The EmbeddedUIExtensionAbility supports application clones. The EmbeddedUIExtensionAbility to start and the UIAbility belong to the same application clone.

The EmbeddedUIExtensionAbility provides related capabilities through the [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) and [UIExtensionContentSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession). In this document, the started EmbeddedUIExtensionAbility is called the provider, and the EmbeddedComponent that starts the EmbeddedUIExtensionAbility is called the client.

#### Developing the EmbeddedUIExtensionAbility Provider

To implement a provider, create an [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability) in DevEco Studio as follows:

1. In the **ets** directory of a module in the project, right-click and choose **New > Directory** to create a directory named **EmbeddedUIExtAbility**.
2. Right-click the **EmbeddedUIExtAbility** directory, and choose **New > File** to create a file named **EmbeddedUIExtAbility.ets**.
3. Open the **EmbeddedUIExtAbility.ets** file and import its dependencies. Customize a class that inherits from **EmbeddedUIExtensionAbility** and implement the lifecycle callbacks **onCreate**, **onSessionCreate**, and **onSessionDestroy**, **onForeground**, **onBackground**, and **onDestroy**.
  ```
  import { EmbeddedUIExtensionAbility, UIExtensionContentSession, Want } from '@kit.AbilityKit';
  
  const TAG: string = '[EmbeddedUIExtAbility]';
  
  export default class EmbeddedUIExtAbility extends EmbeddedUIExtensionAbility {
    onCreate() {
      console.info(TAG, `onCreate`);
    }
  
    onForeground() {
      console.info(TAG, `onForeground`);
    }
  
    onBackground() {
      console.info(TAG, `onBackground`);
    }
  
    onDestroy() {
      console.info(TAG, `onDestroy`);
    }
  
    onSessionCreate(want: Want, session: UIExtensionContentSession) {
      console.info(TAG, `onSessionCreate, want: ${JSON.stringify(want)}`);
      let param: Record<string, UIExtensionContentSession> = {
        'session': session
      };
      let storage: LocalStorage = new LocalStorage(param);
      session.loadContent('pages/extension', storage);
    }
  
    onSessionDestroy(session: UIExtensionContentSession) {
      console.info(TAG, `onSessionDestroy`);
    }
  }
  ```
4. Write the entry page file **pages/extension.ets**, which will be loaded in **onSessionCreate** of the EmbeddedUIExtensionAbility.
  ```
  import { UIExtensionContentSession } from '@kit.AbilityKit';
  
  @Entry()
  @Component
  struct Extension {
    @State message: string = 'EmbeddedUIExtensionAbility Index';
    localStorage: LocalStorage | undefined = this.getUIContext().getSharedLocalStorage();
    private session: UIExtensionContentSession | undefined = this.localStorage?.get<UIExtensionContentSession>('session');
  
    build() {
      Column() {
        Text(this.message)
          .fontSize(20)
          .fontWeight(FontWeight.Bold)
        Button('terminateSelfWithResult').fontSize(20).onClick(() => {
          this.session?.terminateSelfWithResult({
            resultCode: 1,
            want: {
              bundleName: 'com.samples.embeddeduiextensionability',
              abilityName: 'ExampleEmbeddedAbility'
            }});
        })
      }.width('100%').height('100%')
    }
  }
  ```
5. Register the EmbeddedUIExtensionAbility in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module in the project. Set **type** to **embeddedUI** and **srcEntry** to the code path of the EmbeddedUIExtensionAbility.
  ```
  {
    "module": {
      // ···
      "extensionAbilities": [
      // ···
        {
          "name": "EmbeddedUIExtAbility",
          "icon": "$media:startIcon",
          "description": "EmbeddedUIExtAbility",
          "type": "embeddedUI",
          "srcEntry": "./ets/embeddeduiextability/EmbeddedUIExtAbility.ets"
        }
      ]
    }
  }
  ```

#### Developing the EmbeddedUIExtensionAbility Client

You can load the [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability) in the application through the [EmbeddedComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component) on the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) page. Two fields are added to [want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want).parameters for the EmbeddedUIExtensionAbility: **ohos.extension.processMode.hostSpecified** and **ohos.extension.processMode.hostInstance**.

- ohos.extension.processMode.hostSpecified specifies the name of the process in which the EmbeddedUIExtensionAbility that is not started for the first time runs. If this field is not configured, the EmbeddedUIExtensionAbility runs in the same process as the UIExtensionAbility. Example configuration: "ohos.extension.processMode.hostSpecified": "com.ohos.inentexecutedemo:embeddedUI"
- ohos.extension.processMode.hostInstance specifies whether to start the EmbeddedUIExtensionAbility as an independent process. If false is passed in, the EmbeddedUIExtensionAbility is started based on the UIExtensionAbility process model. If true is passed in, a process is created, regardless of the process model configured for the UIExtensionAbility. Example configuration: "ohos.extension.processMode.hostInstance": "true".

If both fields are configured, **ohos.extension.processMode.hostSpecified** takes precedence, meaning that the EmbeddedUIExtensionAbility runs in the specified process.

For example, add the following content to the home page file **pages/Index.ets**:

```
import { Want } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct BasicClass {
  @State message: string = 'Message: ';
  private want: Want = {
    bundleName: 'com.samples.embeddeduiextensionability',
    abilityName: 'EmbeddedUIExtAbility',
    parameters: {
      'ohos.extension.processMode.hostInstance': 'true'
    }
  };

  build() {
    Row() {
      Column() {
        Text(this.message).fontSize(30)
        EmbeddedComponent(this.want, EmbeddedType.EMBEDDED_UI_EXTENSION)
          .width('100%')
          .height('90%')
          .onTerminated((info: TerminationInfo) => {
            this.message = 'Termination: code = ' + info.code + ', want = ' + JSON.stringify(info.want);
          })
          .onError((error: BusinessError) => {
            this.message = 'Error: code = ' + error.code;
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
