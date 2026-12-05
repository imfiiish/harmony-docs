---
title: "ArkTS Widget Adaptation FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-adapt-faq
fileName: arkts-ui-widget-adapt-faq
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended)"
updated: "2026-12-02 11:50:07"
---
# ArkTS Widget Adaptation FAQs

#### Using V2 Decorators for State Management in ArkTS Widgets

ArkTS widget development supports the V2 decorator syntax (such as [@ObservedV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace) and [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2)). You are advised to use V2 decorators to replace the V1 syntax for state management, so as to achieve better component rendering performance and state synchronization capabilities.

For details about the syntax differences, migration procedure, and sample code, see [V1 to V2 Migration Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-v2-migration).

#### Adapting ArkTS Widgets to Dark Mode

The system currently supports both light and dark display modes. To provide a better user experience and ensure visual consistency between widgets and pages, ArkTS widgets support light and dark mode adaptation. For details, see [Implementing Dark and Light Mode Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-dark-light-color-adaptation).

#### App Crash Caused by Importing particleAbility, audio, camera, media, or backgroundTaskManager Modules

#### Symptom

After importing particleAbility, audio, camera, media, or backgroundTaskManager, the app crashes, and the FaultLog points to the relevant call line.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/QeCgJsGGR5OYtP1WY1iKbQ/en-us_image_0000002828669549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=5752065151B4B5BC3D8D53C4B27EF8AE40DF4C212E797DC873E3EC9215D7A8C1)

The code line corresponding to the error is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/sPMgsP6bQyqOxMog9v0NUA/en-us_image_0000002800269666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF8BB1CEFD87119FE43E3A5CF156CE0FD0C7EE9DB5A277E27740F3BB246E1A9A)

#### Possible Causes

The FormExtensionAbility of ArkTS widgets does not support loading the above modules. For details, see [@ohos.app.form.FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability). Forcibly loading these modules results in an undefined object, which causes a JS crash when used.

#### Solution

Check the import chain of FormExtensionAbility, and separate the files that involve the above modules from the files used by the ArkTS widget to prevent them from being loaded by FormExtensionAbility.
