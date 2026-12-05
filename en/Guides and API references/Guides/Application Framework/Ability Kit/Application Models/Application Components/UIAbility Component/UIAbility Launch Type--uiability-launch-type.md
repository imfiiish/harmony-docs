---
title: "UIAbility Launch Type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-launch-type
fileName: uiability-launch-type
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components > UIAbility Component"
updated: "2026-12-02 11:51:38"
---
# UIAbility Launch Type

The launch type of the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) component refers to the state of the UIAbility instance at startup. Three launch types are available:

- [Singleton](#singleton)
- [Multiton](#multiton)
- [Specified](#specified)

standard is the former name of multiton and provides the same effect as the multiton mode.

#### Singleton

singleton is the default launch type.

Each time [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability) is called, if a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) instance of this type already exists in the application process, the instance is reused. In other words, UIAbility of this type can have only one instance in the system, meaning that only one mission is displayed in the recent task list.

**Figure 1** Demonstration effect in singleton mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/OtNfngX6SQKrvVjdDXZj_w/en-us_image_0000002800268570.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=795D93E1235781A28121AF82531FFE32F14AB9FE7B852CAA9A8419FE86F3562D)

If [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability) is called to start an existing UIAbility instance in singleton mode, that instance is started, and no new UIAbility instance is created. In this case, the [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) callback is invoked, but the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) and [onWindowStageCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onwindowstagecreate) callbacks are not. If **startAbility()** is called to start an instance that is being started, error code 16000082 will be returned.

To use the singleton mode, set **launchType** in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) to **singleton**.

```
{
  "module": {
    // ···
    "abilities": [
    // ···
      {
        "launchType": "singleton",
        // ···
      }
    // ···
    ]
  }
}
```

#### Multiton

In multiton mode, each time [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability) is called, a new [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) instance is created in the application process. Multiple missions are displayed for UIAbility of this type in the recent task list.

**Figure 2** Demonstration effect in multiton mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/KzG_C1apSm673q3lJWVS5w/en-us_image_0000002800108632.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCC1F45BDA607ED4EA2F674493AAA1FD37915A1C00185D4B9362600BE332D363)

To use the multiton mode, set **launchType** in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) to **multiton**.

```
{
  "module": {
    // ···
    "abilities": [
    // ···
      {
        "launchType": "multiton",
        // ···
      }
    // ···
    ]
  }
}
```

#### Specified

The specified mode is used in some special scenarios. For example, in a document application, you may want a document instance to be created each time you create a document, and you may also want to use the same document instance when you open an existing document.

**Figure 3** Principle in specified mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/F4g5IZcBSNy6SMkxNMyKsA/en-us_image_0000002828548527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AD82F9FD894FCCCD72EF612106692047536F71142849648E18D197E44C1D2F3)

This section assumes that an application has two [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) instances: EntryAbility and SpecifiedAbility, and EntryAbility will start SpecifiedAbility in specified mode. The basic principle is as follows:

1. EntryAbility calls startAbility() and sets a unique key in the parameters field of Want to identify SpecifiedAbility.
2. Before starting SpecifiedAbility, the system invokes the onAcceptWant() lifecycle callback of the corresponding AbilityStage to obtain the key that identifies the target UIAbility.
3. The system matches the UIAbility based on the key obtained.
  - If a UIAbility instance is matched, that UIAbility instance is started, and its onNewWant() lifecycle callback is invoked.
  - If no UIAbility instance is matched, a new UIAbility instance is created, and its onCreate() and onWindowStageCreate() lifecycle callbacks are invoked.

**Figure 4** Demonstration effect in specified mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/-dU90L9sR5O-hOQ0G2-R_Q/en-us_image_0000002828668453.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1AD6DA15BFBC6F8BF4F4AE206E17430C0535B14838AF02C2F2F74A32FC68AF6)

1. In SpecifiedAbility, set **launchType** in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) to **specified**.
  ```
  {
    "module": {
      // ···
      "abilities": [
        {
          "launchType": "specified",
          // ···
        }
      // ···
      ]
    }
  }
  ```
2. In EntryAbility, pass the custom parameter **instanceKey** as the unique identifier into the [want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) parameter in [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability) to specify the target UIAbility instance. In the example, **instanceKey** is set to **'KEY'**.
  ```
  // Configure a unique key for each UIAbility instance.
  // For example, in the document usage scenario, use the document path as the key.
  import { common, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  const TAG: string = '[SpecifiedPage]';
  const DOMAIN_NUMBER: number = 0xFF00;
  
  function getInstance(): string {
    return 'KEY';
  }
  
  @Entry
  @Component
  struct SpecifiedPage {
    private KEY_NEW = 'KEY';
  
    build() {
      Row() {
        Column() {
          // ...
          // Replace $r('app.string.new_doc') with the actual resource file. In this example, the value in the resource file is "Create a document".
          Button($r('app.string.new_doc'))
          // ...
            .onClick(() => {
              let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
              // context is the UIAbilityContext of the initiator UIAbility.
              let want: Want = {
                deviceId: '', // An empty deviceId indicates the local device.
                bundleName: 'com.samples.uiabilitylaunchtype',
                abilityName: 'SpecifiedFirstAbility',
                moduleName: 'entry', // moduleName is optional.
                parameters: {
                  // Custom information.
                  instanceKey: this.KEY_NEW
                }
              };
              context.startAbility(want).then(() => {
                hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in starting SpecifiedAbility.');
              }).catch((err: BusinessError) => {
                hilog.error(DOMAIN_NUMBER, TAG, `Failed to start SpecifiedAbility. Code is ${err.code}, message is ${err.message}`);
              });
              this.KEY_NEW = this.KEY_NEW + 'a';
            })
  
          // Replace $r('app.string.open_old_doc') with the actual resource file. In this example, the value in the resource file is "Open a saved document".
          Button($r('app.string.open_old_doc'))
          // ...
            .onClick(() => {
              let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
              // context is the UIAbilityContext of the initiator UIAbility.
              let want: Want = {
                deviceId: '', // An empty deviceId indicates the local device.
                bundleName: 'com.samples.uiabilitylaunchtype',
                abilityName: 'SpecifiedSecondAbility',
                moduleName: 'entry', // moduleName is optional.
                parameters: {
                  // Custom information.
                  instanceKey: getInstance()
                }
              };
              context.startAbility(want).then(() => {
                hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in starting SpecifiedAbility.');
              }).catch((err: BusinessError) => {
                hilog.error(DOMAIN_NUMBER, TAG, `Failed to start SpecifiedAbility. Code is ${err.code}, message is ${err.message}`);
              });
              this.KEY_NEW = this.KEY_NEW + 'a';
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
3. Set the UIAbility identifier based on the [onAcceptWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onacceptwant) lifecycle callback of the AbilityStage corresponding to SpecifiedAbility. In the example, the identifier is set to **SpecifiedAbilityInstance_KEY**.
  ```
  import { AbilityStage, Want } from '@kit.AbilityKit';
  
  export default class MyAbilityStage extends AbilityStage {
    onAcceptWant(want: Want): string {
      // In the AbilityStage instance of the callee, a key string corresponding to a UIAbility instance is returned for UIAbility whose launch type is specified.
      // In this example, SpecifiedAbility of module1 is returned.
      if (want.abilityName === 'SpecifiedFirstAbility' || want.abilityName === 'SpecifiedSecondAbility') {
        // The returned KEY string is a custom string.
        if (want.parameters) {
          return `SpecifiedAbilityInstance_${want.parameters.instanceKey}`;
        }
      }
      return 'MyAbilityStage';
    }
  }
  ```
  1. If startAbility() is called to start an existing UIAbility instance in specified mode, and the onAcceptWant() callback of AbilityStage matches that UIAbility instance, that instance is started, and no new UIAbility instance is created. In this case, the onNewWant() callback is invoked, but the onCreate() and onWindowStageCreate() callbacks are not.
  2. AbilityStage is not automatically generated by default in the project of DevEco Studio. For details about how to create an AbilityStage file, see AbilityStage Component Container.
  For example, in the document application, different keys are bound to different document instances. Each time a document is created, a new key (for example, file path) is passed in, and a new [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) instance is created when the UIAbility is started in [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage). However, when an existing document is opened, the same UIAbility instance is started again in AbilityStage.
  The following steps are used as an example.
  1. Open file A. A UIAbility instance, UIAbility instance 1, is started.
  2. Close the process of file A in the recent task list. UIAbility instance 1 is destroyed. Return to the home screen and open file A again. A new UIAbility instance, UIAbility instance 2, is started.
  3. Return to the home screen and open file B. A new UIAbility instance, UIAbility instance 3, is started.
  4. Return to the home screen and open file A again. UIAbility instance 2 is started. This is because the system automatically matches the key with the UIAbility instance and starts the UIAbility instance that has a matching key. In this example, UIAbility instance 2 has the same key as file A. Therefore, the system pulls back UIAbility instance 2 and focuses it without creating a new instance.

#### Sample Code

- UIAbility Launch Mode
