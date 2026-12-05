---
title: "Adding an Ability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-add-new-ability
fileName: ide-add-new-ability
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules"
updated: "2026-12-03 06:51:28"
---
# Adding an Ability

An ability is an abstraction of the capabilities of an app/atomic service. A module of an app can contain one or more abilities, while a module of an atomic service can contain only one ability. To understand the ability, first familiarize yourself with the two application models:

- Feature Ability (FA) model: This model is supported since API version 7, and no longer recommended.
- Stage model: This model is supported since HarmonyOS 3.1 Developer Preview. It is the mainstream model with a long evolution plan. In this model, classes such as AbilityStage and WindowStage are provided as the stages of app components and windows. That is why it is named stage model.
  The stage model comes with two types of abilities:
  - UIAbility: has the UI and supports user interaction. For details, see UIAbility Overview.
  - ExtensionAbility: provides scenario-specific extension capabilities. For details, see ExtensionAbility Component. Currently, atomic services do not support the ExtensionAbility component.

#### Adding an Ability in the Stage Model

#### Adding a UIAbility to a Module

1. Right-click a module and choose **New** > **Ability** from the shortcut menu.
2. Set the ability name and other fields, and click **Finish**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/61GpUHozRrGwE3USvY3_ww/en-us_image_0000002792864004.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C36D7F7468C9A0194A4ECC654D7784EC71AF1AB328335B57CCDBAF095A8953B)

#### Adding an ExtensionAbility to a Module

Since DevEco Studio 6.1.0 Beta2, you can add RemoteNotificationAbility to modules of projects for telematics devices (Car type) using API version 23 or later.

Since version 26.0.0, you can add Agent and AgentUI to modules of projects using API version 26.0.0 or later.

1. Right-click a module, choose **New** > **Extension Ability** from the shortcut menu, and select a scenario. Adding an ExtensionAbility is only available for **Application** projects.
  - If the type of the created module is HAP, the following extension abilities are supported:
    - EmbeddedUIExtensionAbility: provides the capability of embedded UIs across processes.
    - BackupAbility: provides the capability of app data backup and restoration.
    - WorkScheduler: provides deferred task capabilities.
    - RemoteNotificationAbility: provides callbacks for obtaining scenario-specific message data and destroying the lifecycle. Currently, this ability can be used only on phones, tablets, 2-in-1 devices, and automobile head units.
    - Driver: provides the driver-related extension framework. This type can be created only when the project contains only 2-in-1 devices.
    - Agent: provides the agent extensionagent extension capability.
    - AgentUI: provides the capability for rendering agent UIs on the device.
  - If the type of the created module is HAR or HSP, the following extension abilities are supported:
    - EmbeddedUIExtensionAbility: provides the capability of embedded UIs across processes.
    - WorkScheduler: provides deferred task capabilities.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/4fqsSVt6Qn6S7kTqKec_ow/en-us_image_0000002793023964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E8997DBE91CFF9519B5E311E031666708D1405C38A0195E926089C1EE3A6B33)
2. Set the ability name and click **Finish**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/RX2QK3bKTf-LatrTijXpVg/en-us_image_0000002821743907.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=66B6F0337495E346E4552E36D5DA524C53F2888C47BE2DA666F4D78B4A586DFE)

#### Adding an Ability in the FA Model

#### Creating a Particle Ability

1. Right-click a module and choose **New** > **Ability** > an ability template from the shortcut menu.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/d8MA8vglQlKQrjv0rbTboQ/en-us_image_0000002821823911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E13D3C9CA6E1E007CDFB9F1A4B26345438F2072162382BFDE19132B4B2C598D)
2. Set the basic information about the ability based on the ability template you have selected.
  - Ability name: name of the ability, which consists of uppercase letters, lowercase letters, digits, and underscores (_).
  - Language: programming language of the ability.
3. When you have finished, click **Finish**. You can then view and edit the new ability in the corresponding module of the project directory.

#### Creating a Feature Ability

1. Right-click a module and choose **New** > **Ability** > an ability template from the shortcut menu.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/5ZPPM59kREa1Nj2PTygh3w/en-us_image_0000002821823909.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=2666DDBD5C9A8E0BBD827AA9B2A8C61193EC7D8CECFC5DA0CB6684AC6796AB13)
2. Set the basic information about the ability based on the ability template you have selected.
  - Ability name: name of the ability, which consists of uppercase letters, lowercase letters, digits, and underscores (_).
  - Launcher ability: whether the ability launcher icon is displayed on the home screen. A HAP can have multiple launcher icons to start different feature abilities.
  - Language: programming language of the ability.
3. When you have finished, click **Finish**. You can then view and edit the ability in the corresponding module of the project directory.
