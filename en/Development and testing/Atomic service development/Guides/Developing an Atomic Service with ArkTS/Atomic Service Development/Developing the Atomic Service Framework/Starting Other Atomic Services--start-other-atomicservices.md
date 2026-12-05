---
title: "Starting Other Atomic Services"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/start-other-atomicservices
fileName: start-other-atomicservices
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Developing the Atomic Service Framework"
updated: "2026-11-19 02:50:14"
---
# Starting Other Atomic Services

You can start atomic services externally in different ways, including using App Linking links and the **openAtomicService** API. Each method has its unique advantages and applicable scenarios. You can select a method based on your specific requirements to quickly start and use an atomic service.

#### Methods of Starting an Atomic Service

| Start Method | Applicable To | Redirection Experience of Users | Development Description |
| --- | --- | --- | --- |
| Start the atomic service through [App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-applinking). | Start the atomic service from service notifications, SMS messages, emails, and web pages. Start the atomic services via HTML5 and WebView in applications or atomic services. | Except for some applications that control their own page redirection rules, the redirection experience is subject to the [Redirection Rules](#redirection-rules). | 1. Start the atomic service through a link, which is usually used in notifications and web pages. 2. The maximum validity period of an atomic service link is 90 days. |
| Start the atomic service through the [openAtomicService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openatomicservice12) API. | Start the atomic service from an application or atomic service. | - If the target atomic service is a system atomic service, direct redirection is performed. - If the target atomic service is a third-party atomic service, a confirmation dialog box is displayed. The atomic service can be started after the user agrees. | 1. Start the atomic service through an API in an application or atomic service. This method is often used for application function extension. 2. Only the app ID of the target atomic service is required, and there is no validity period restriction. |

#### Redirection Rules

| **Caller** | **Target Party** | **Redirection Experience** |
| --- | --- | --- |
| System application | Atomic service and application | Direct redirection without a dialog box |
| Third-party atomic service | System application and system atomic service | Direct redirection without a dialog box |
| Third-party atomic service | Third-party atomic service (from different entities) | A dialog box is displayed each time for confirmation. The redirection is allowed after the user agrees. |
| Third-party atomic service | Third-party atomic service (from the same account group within an entity) | A dialog box is displayed for confirmation for the first time. The user will not be asked again within 30 days after they agree. |
| Third-party atomic service | Third-party application (from different entities) | Not allowed. |
| Third-party atomic service | Third-party application (from the same account group within an entity; [application integrated with Payment Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-introduction)) | A dialog box is displayed for confirmation for the first time. The user will not be asked again within 30 days after they agree. |
| Third-party application | System application and system atomic service | Direct redirection without a dialog box |
| Third-party application | Third-party atomic service | A dialog box is displayed each time for confirmation. The redirection is allowed after the user agrees. |

#### Unrecommended Start Modes

| **Unrecommended Start Mode** | **Reason** |
| --- | --- |
| [Start an atomic service through Deep Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/deep-linking-startup). | Deep Linking is mainly used to start installed applications. For atomic services, its application is limited. If the target atomic service is not installed on the user device, the user cannot be reached. |
| Start an atomic service through [FunctionalButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton). | When the **FunctionalButton** component is used to access an atomic service, if you need to obtain information that is not open, the development cost will increase. |
| Start an atomic service through [startAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability)/[startAbilityForResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startabilityforresult). | When this API is used to start an atomic service, you need to obtain information that is not open, which increases the development cost. |

#### Starting an Atomic Service Through App Linking

An atomic service link is a ciphertext URL service designed for atomic service developers. Users can tap a link to start any page within an atomic service seamlessly and instantly. You can generate and configure a dedicated link for your atomic service and set its validity period to precisely control the time and scope of users' access, so that users can be redirected to a specific page of the atomic service within the validity period.

For example, after receiving a link for airtime top-up, a user can tap the link to instantly access the corresponding atomic service page.

**Prerequisites**

- **Version restrictions:** This function is available only to HarmonyOS 5.0 or later and atomic services of HarmonyOS API version 12 or later.
- Your account is an [enterprise developer](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489) account.
- You have [created a project](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-project-0000002242804048) in AppGallery Connect.
- You have [enabled App Linking](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-applinking-enable-0000001058870473) in AppGallery Connect.
- You have [created an atomic service link](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-applinking#section48651523147) for the project.
  The maximum validity period of a link is 90 days. If the validity period exceeds 90 days, you need to reconfigure and release the link.
- Your project must contain released atomic services (currently, only atomic services of HarmonyOS API version 12 or later are supported). For details, see [Creating an Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706), [instructions on debugging an atomic service](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-debug-overview-0000001955332054), and [Releasing an Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-0000002327731065).

#### Using the **openLink** API to Redirect to a Specified Page of an Atomic Service

The caller application passes the link of the target atomic service through the [UIAbilityContext.openLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) API to start the target atomic service. You can perform compilation based on service requirements. If there is a matching atomic service, it is directly opened. Otherwise, an exception is thrown for processing.

1. Create an atomic service link in AppGallery Connect. If you need to redirect to a specified page when starting the target atomic service, you can configure static custom parameters in this phase. For details, see [Creating an Atomic Service Link](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-applinking#section48651523147).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/mx4i4eNOTmKlPSKz9Lb7ig/en-us_image_0000002787027426.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0D68616F53BBF844CD9B67B8716F00CBAA2B81B3FAA0361B77630E70372D93C)
  For example, open the **menu** page and enter the page path in the customized parameters.
  ```
  pagePath=pages/menu
  ```
  - To redirect users to a page in a subpackage, you need to set pagePath to @bundle:bundleName/moduleName/path/page file name, for example, pagePath=@bundle:com.atomicservice.123456789/library/ets/pages/menu.
  - The requirements for custom parameters of an ASCF atomic service are slightly different. For details, see the instructions on obtaining the link to an ASCF atomic service.
2. Parse the custom parameters in the **onCreate()** lifecycle callback of the ability (for example, EntryAbility) of the atomic service, and use **openLink** to redirect to it.
  ```
  // EntryAbility.ets
  import { UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { window } from '@kit.ArkUI';
  
  export default class EntryAbility extends UIAbility {
    // Save the page to be redirected to from the atomic service link in router mode.
    pagePath: string = '';
  
    onCreate(want: Want): void {
      this.resolvePagePath(want);
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
    }
  
      onWindowStageCreate(windowStage: window.WindowStage): void {
      // Main window is created, set main page for this ability
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  
      if(this.pagePath){
        windowStage.loadContent(this.pagePath, (err) => {
          if (err.code) {
            hilog.error(0x0000, 'testTag', '%{public}s', `Failed to load the content, cause: ${JSON.stringify(err)}`);
            return;
          }
          hilog.info(0x0000, 'testTag', '%{public}s', 'Succeeded in loading the content.');
        });
      }
      else{
        windowStage.loadContent('pages/Index', (err) => {
          if (err.code) {
            hilog.error(0x0000, 'testTag', '%{public}s', `Failed to load the content, cause: ${JSON.stringify(err)}`);
            return;
          }
          hilog.info(0x0000, 'testTag', '%{public}s', 'Succeeded in loading the content.');
        });
      }
    }
  
    resolvePagePath(want: Want){
      // Obtain the passed link information from want. For example, the passed URL is https://hoas.drcn.agconnect.link/9P7g.
      let uri = want?.uri;
      hilog.info(0x0000, 'testTag', '%{public}s', `uri is: ${uri}`);
      if (uri) {
        // Parse the page redirected to through router.
        this.pagePath =  want.parameters?.['pagePath'] as string;
        hilog.info(0x0000, 'testTag', '%{public}s', `pagePath is: ${this.pagePath}`);
      }
    }
  }
  ```
  ```
  // index.ets
  Button('start link', { type: ButtonType.Capsule, stateEffect: true })
    .width('87%')
    .height('5%')
    .margin({ bottom: '12vp' })
    .onClick(() => {
      let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // Use the atomic service link you configured.
      let link: string = 'xxxxx';
      context.openLink(link)
        .then(() => {
          // Execute the normal service.
          console.info('openAtomicService succeed');
        })
        .catch((error: BusinessError) => {
          // Process service logic errors.
          console.error(`openAtomicService failed, code is ${err.code}, message is ${err.message}`);
        });
    })
  ```

#### Starting an Atomic Service Through an API

You can call the [openAtomicService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openatomicservice12) API to start an atomic service. The **openAtomicService** API can be used to start EmbeddableUIAbility in pop-up mode and return the result. This API uses a promise to return the result. It can be called only in the main thread.

**Prerequisites**

1. Call this API in the main thread.
2. Obtain the app ID of the atomic service to be started.
3. To directly access a specified atomic service page, you need to configure the [options parameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-atomicserviceoptions).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/cO-vInfHRpuLzYpX5IiRsA/en-us_image_0000002816266821.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FD1C2D6467C0102E5EDDE3FC1F5F433A40A5F06815B21D12A9E9D0BCEC65134)

**Sample code on the caller side:**

```
// page/xxx.ets
let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext
// App ID of the atomic service to be started.
let appId: string = '123456';
// Custom options parameter.
let options: AtomicServiceOptions = {
  displayId: 0
  path:'pages/Detail'
};
try {
  context.openAtomicService(appId, options)
    .then((result: common.AbilityResult) => {
      // Execute the normal service.
      console.info('openAtomicService succeed');
    })
    .catch((err: BusinessError) => {
      // Process service logic errors.
      console.error(`openAtomicService failed, code is ${err.code}, message is ${err.message}`);
    });
} catch (err) {
  // Process input parameter errors.
  let code = (err as BusinessError).code;
  let message = (err as BusinessError).message;
  console.error(`openAtomicService failed, code is ${code}, message is ${message}`);
}
```

**Sample code on the target atomic service side:**

```
// page/xxx.ets
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';

export default class FuncAbilityA extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // Receive the parameters passed by the UIAbility of the caller.
    let funcAbilityWant = want;
    let info = funcAbilityWant?.parameters?.info;
    router.pushUrl({
        url: funcAbilityWant?.path // Parse the address parameter carried in want.
    }, router.RouterMode.Standard, (err) => {
    if (err) {
      console.error(`Invoke pushUrl failed, code is ${err.code}, message is ${err.message}`);
      return;
    }
    console.info('Invoke pushUrl succeeded.');
  });
  }
  // ...
}
```
