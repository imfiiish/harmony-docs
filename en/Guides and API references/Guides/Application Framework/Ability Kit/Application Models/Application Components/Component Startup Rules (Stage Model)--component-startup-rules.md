---
title: "Component Startup Rules (Stage Model)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/component-startup-rules
fileName: component-startup-rules
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components"
updated: "2026-12-02 11:51:11"
---
# Component Startup Rules (Stage Model)

Component startup refers to the behavior of starting or connecting to an application component.

- Start the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability), ServiceExtensionAbility, and DataShareExtensionAbility components. For example, you can use [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability), **startServiceExtensionAbility()**, [startAbilityByCall()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startabilitybycall), and [openLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12).
- Connect to the ServiceExtensionAbility and DataShareExtensionAbility components. For example, you can use [connectServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#connectserviceextensionability) and **createDataShareHelper()**.

#### General Component Startup Rules

To deliver a better user experience, the system restricts the following behavior:

- A background application randomly displays a dialog box, such as an ads pop-up.
- Background applications wake up each other. This type of behavior occupies system resources and increases power consumption, or even causes system frozen.
- A foreground application randomly redirects to another application, for example, redirecting to the payment page of another application. This type of behavior poses security risks.

In view of this, the system formulates a set of component startup rules, as follows:

- Before starting a component of another application, check whether the component can be called by others.
  If the **exported** field of the component is set to **true**, the component can be called by other applications. If the field is set to **false**, the component cannot be called by other applications. If this is the case, you must also verify the permission **ohos.permission.START_INVISIBLE_ABILITY**, which is available only for system applications. For details about the **exported** fields, see [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities).
- Before starting a UIAbility component of a background application, verify the permission **ohos.permission.START_ABILITIES_FROM_BACKGROUND**, which is available only for system applications.
  - An application is considered as a foreground application only when the application process gains focus or its UIAbility component is running in the foreground.
  - For 2-in-1 devices and tablets:
    - Starting from API version 18, if an application has a floating window in the foreground, it can start other abilities without checking the BACKGROUND permission after the application moves to the background.
    - Starting from API version 21 onwards, if an application is already in the status bar, it can start its own UIAbility without checking the BACKGROUND permission after the application moves to the background.
- Before using **startAbilityByCall()** to start a component running on another device, verify the permission **ohos.permission.DISTRIBUTED_DATASYNC**.

The component startup rules described above apply from API version 9 onwards. The specific version when new rules come into effect is noted separately within the rules. Familiarity with these rules helps you prevent service exceptions.

#### Intra-Device Component Startup Rules

The rules for starting components on the same device vary in the following scenarios:

- Starting the UIAbility component
- Starting the ServiceExtensionAbility and DataShareExtensionAbility components
- Using [startAbilityByCall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startabilitybycall) to start the UIAbility component

The BACKGROUND and CALL permissions in the following figure refer to ohos.permission.START_ABILITIES_FROM_BACKGROUND and ohos.permission.ABILITY_BACKGROUND_COMMUNICATION, respectively.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Jd4ytY5uRVOpZQc5nTjAXA/en-us_image_0000002828548535.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC17379FA34B86D7272E4D6AE6A8F50E9995015C736E32C62F801A98DAC612BA)

#### Inter-Device Component Startup Rules

The rules for starting components on a different device vary in the following scenarios:

- Starting the UIAbility component
- Starting the ServiceExtensionAbility and DataShareExtensionAbility components
- Using [startAbilityByCall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startabilitybycall) to start the UIAbility component

The BACKGROUND and DATASYNC permissions in the following figure refer to ohos.permission.START_ABILITIES_FROM_BACKGROUND and ohos.permission.DISTRIBUTED_DATASYNC, respectively.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/aLcf2S70Sy2BHE3NHOUL-g/en-us_image_0000002828668461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=80FCC7FC5F7B970CDDF4E0016608708D785C5590C9C6D99CD0B91F3E18C95B7B)
