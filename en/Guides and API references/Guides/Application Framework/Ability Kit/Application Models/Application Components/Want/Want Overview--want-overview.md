---
title: "Want Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/want-overview
fileName: want-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components > Want"
updated: "2026-12-02 11:51:21"
---
# Want Overview

#### Definition and Usage of Want

[Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) is an object that transfers information between application components. It is often used as a parameter of [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability). For example, when UIAbilityA needs to start UIAbilityB and transfer some data to UIAbilityB, it can use the **want** parameter in **startAbility()** to transfer the data.

**Figure 1** Want usage

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/jz9wFOtYQ-GZvvE_CCOmgQ/en-us_image_0000002828548531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A78FBE5B4199D83B524143389CCEC8600193340CB5DF273D6D5F707ABA90485)

#### Types of Want

- **Explicit Want**: If **abilityName** and **bundleName** are specified in the [want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) parameter when starting an application component, explicit Want is used.
  Explicit Want is usually used to start another application component in the same application. You can use the bundle name and ability name in the Want object to specify the target component. When there is an explicit object to process the request, explicit Want is a simple and effective way to start the target application component.
  Starting from API version 12, it is not recommended that third-party applications start other applications by specifying an ability (implicit Want mode). Instead, the [linking mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-startup-overview#application-links) is recommended.
  ```
  import { common, Want } from '@kit.AbilityKit';
  // ···
  
  let wantInfo: Want = {
    deviceId: '', // An empty deviceId indicates the local device.
    bundleName: 'com.samples.wantoverview',
    abilityName: 'ExplicitAbility',
  };
  ```
- **Implicit Want**: If **abilityName** is not specified in the [want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) parameter when starting an application component, implicit Want is used.
  Implicit Want can be used when the object used to process the request is unclear and the current application wants to use a capability (defined by the [skills tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#skills)) provided by another application. The system matches all applications that declare to support the capability. For example, for a link open request, the system matches all applications that support the request and provides the available ones for users to select.
  ```
  import { common, Want } from '@kit.AbilityKit';
  // ···
  
  let wantInfo: Want = {
    // Uncomment the line below if you want to implicitly query data only in the specific bundle.
    // bundleName: 'com.example.myapplication',
    action: 'ohos.want.action.search',
    // entities can be omitted.
    entities: ['entity.system.browsable'],
    uri: 'https://www.test.com:8080/query/student',
    type: 'text/plain',
  };
  ```
  - Depending on the application component matching result, the following cases may be possible when you attempt to use implicit Want to start the application component.
    - No application component is matched. The startup fails.
    - An application component that meets the conditions is matched. That application component is started.
    - Multiple UIAbility components that meet the conditions are matched. A dialog box is displayed for users to select one of them.
  - In the scenario for starting the ServiceExtensionAbility component:
    - If the want parameter passed in contains abilityName, the ServiceExtensionAbility component cannot be started through implicit Want.
    - If the want parameter passed in contains bundleName, the startServiceExtensionAbility() method can be used to implicitly start the ServiceExtensionAbility component. By default, the ServiceExtensionAbility component with the highest priority is returned. If all the matching ServiceExtensionAbility components have the same priority, the first ServiceExtensionAbility component is returned.
