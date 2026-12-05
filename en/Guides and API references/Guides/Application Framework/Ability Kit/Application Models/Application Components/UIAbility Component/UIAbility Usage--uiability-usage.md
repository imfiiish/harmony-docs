---
title: "UIAbility Usage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage
fileName: uiability-usage
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components > UIAbility Component"
updated: "2026-12-02 11:51:46"
---
# UIAbility Usage

When using the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) component, you must specify a startup page and obtain the context, [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext).

#### Specifying the Startup Page of UIAbility

If no startup page is specified, a white screen occurs after the application is started. You can use [loadContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9) of [WindowStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage) to set the startup page in the [onWindowStageCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onwindowstagecreate) callback of the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) instance.

```
import { UIAbility } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';
// ···

export default class EntryAbility extends UIAbility {
// ···

  onWindowStageCreate(windowStage: window.WindowStage): void {
    // Main window is created. Set a main page for this ability.
    windowStage.loadContent('pages/Index', (err) => {
      // ···
    });
  }

// ···
}
```

When you create UIAbility in DevEco Studio, the UIAbility instance loads the **Index** page as its startup page. Therefore, you only need to replace the **Index** page path with the required startup page path.

#### Obtaining the Context of UIAbility

The [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) class has its own context, which is an instance of the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) class. The [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) class has attributes such as **abilityInfo** and **currentHapModuleInfo**. UIAbilityContext can be used to obtain the UIAbility configuration information, such as the code path, bundle name, ability name, and environment status required by the application. It can also be used to obtain methods to operate the UIAbility instance, such as [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability), [connectServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#connectserviceextensionability), and [terminateSelf()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#terminateself).

The [getHostContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#gethostcontext12) API enables you to obtain the context of the ability (either UIAbilityContext or [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)) on the current page.

- You can use **this.context** to obtain the context of a UIAbility instance.
  ```
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  // ···
  
  export default class EntryAbility extends UIAbility {
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      // Obtain the context of the UIAbility instance.
      let context = this.context;
    }
  // ···
  }
  ```
- Import the context module and define the **context** variable in the component.
  ```
  import { common, Want } from '@kit.AbilityKit';
  
  @Entry
  @Component
  struct EventHubPage {
    private context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    startAbilityTest(): void {
      let want: Want = {
        // Want parameter information.
        // ...
      };
      this.context.startAbility(want);
    }
  
    // Page display.
    build() {
      // ...
    }
  }
  ```
  You can also define variables after importing the context module but before using [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext).
  ```
  import { common, Want } from '@kit.AbilityKit';
  // ...
  
  @Entry
  @Component
  struct BasicUsage {
    startAbilityTest(): void {
      let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      let want: Want = {
        // Want parameter information.
        // ...
      };
      context.startAbility(want);
    }
  
    // Page display.
    build() {
      // ...
    }
  }
  ```
- To stop the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) instance after the service is not needed, call [terminateSelf()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#terminateself).
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const DOMAIN = 0x0000;
  
  @Entry
  @Component
  struct BasicUsage {
    // ...
  
    // Page display.
    build() {
      Column() {
        // ...
  
        Button('FuncAbilityB')
          .onClick(() => {
            let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            try {
              context.terminateSelf((err: BusinessError) => {
                if (err.code) {
                  // Process service logic errors.
                  hilog.error(DOMAIN, 'terminateSelf', `terminateSelf failed, code is ${err.code}, message is ${err.message}.`);
                  return;
                }
                // Carry out normal service processing.
                hilog.info(DOMAIN, 'terminateSelf', `terminateSelf succeed.`);
              });
            } catch (err) {
              // Capture the synchronization parameter error.
              let code = (err as BusinessError).code;
              let message = (err as BusinessError).message;
              hilog.error(DOMAIN, 'terminateSelf', `terminateSelf failed, code is ${code}, message is ${message}.`);
            }
          })
          // ...
      }
      // ...
    }
  }
  ```

#### Obtaining Information About the UIAbility Launcher

When the launcher ability (UIAbilityA) starts the target ability (UIAbilityB) using **startAbility**, UIAbilityB can obtain information about UIAbilityA, such as its PID, bundle name, and ability name, through the [parameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) parameter.

1. Tap the **Start UIAbilityB** button in UIAbilityA to start UIAbilityB.
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    @State context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    build() {
      List({ space: 4 }) {
        ListItem() {
          Button('terminateSelf').onClick(() => {
            this.context.terminateSelf()
          })
            .width('100%')
  
        }
  
        ListItem() {
          // Replace $r('app.string.Start_UIAbilityB') with the actual resource file. In this example, the value in the resource file is "Start UIAbilityB".
          Button($r('app.string.Start_UIAbilityB'))
            .onClick((event: ClickEvent) => {
              let want: Want = {
                bundleName: this.context.abilityInfo.bundleName,
                abilityName: 'UIAbilityB',
              };
  
              this.context.startAbility(want, (err: BusinessError) => {
                if (err.code) {
                  console.error(`Failed to startAbility. Code: ${err.code}, message: ${err.message}.`);
                }
              });
          })
            .width('100%')
        }
      }
      .listDirection(Axis.Vertical)
      .backgroundColor(0xDCDCDC).padding(20)
      .margin({top:250})
    }
  }
  ```
2. In the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) lifecycle of UIAbilityB, obtain and print the PID, bundle name, and ability name of UIAbilityA.
  ```
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { window } from '@kit.ArkUI';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const DOMAIN = 0x0000;
  
  export default class UIAbilityB extends UIAbility {
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      // The caller does not need to manually pass parameters. The system automatically passes the caller's information to the Want object.
      hilog.info(DOMAIN, 'UIAbilityB', `onCreate, callerPid: ${want.parameters?.['ohos.aafwk.param.callerPid']}.`);
      hilog.info(DOMAIN, 'UIAbilityB', `onCreate, callerBundleName: ${want.parameters?.['ohos.aafwk.param.callerBundleName']}.`);
      hilog.info(DOMAIN, 'UIAbilityB', `onCreate, callerAbilityName: ${want.parameters?.['ohos.aafwk.param.callerAbilityName']}.`);
    }
  
    onDestroy(): void {
      hilog.info(DOMAIN, 'UIAbilityB', `UIAbilityB onDestroy.`);
    }
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      hilog.info(DOMAIN, 'UIAbilityB', `Ability onWindowStageCreate.`);
  
      windowStage.loadContent('context/BasicUsage', (err) => {
        if (err.code) {
          hilog.error(DOMAIN, 'UIAbilityB', `Failed to load the content, error code: ${err.code}, error msg: ${err.message}.`);
          return;
        }
        hilog.info(DOMAIN, 'UIAbilityB', `Succeeded in loading the content.`);
      });
    }
  }
  ```
