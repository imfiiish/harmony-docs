---
title: "Creating an Insight Intent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-intent
fileName: ide-insight-intent
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules"
updated: "2026-12-03 06:51:35"
---
# Creating an Insight Intent

In DevEco Studio you can create an insight intent to help your app understand user intents and provide services rightly where they are needed.

#### Constraints

- Insight intents can be created only in projects of API version 11 or later.
- Insight intents can be created only for HAPs in projects in the stage model.

#### Procedure

1. Right-click a module or a file in a module and choose **New** > **Insight Intent** from the shortcut menu. In the displayed dialog box, set the following fields:
  - Intent domain: domain of the insight intent.
  - Source entry name: name of the entry code file for the insight intent.
  - Intent Settings: additional settings of the insight intent. The following uses MusicDomain as an example:
    - PlayMusic: whether to enable the insight intent for playing a specified song. By default, enabling this option requires a linked UIAbility. In Ability name, specify the ability to link.
    - PlayMusicList: whether to enable the insight intent for playing a specified playlist. By default, enabling this option requires a linked UIAbility. In Ability name, specify the ability to link.
    **PlayMusic** and **PlayMusicList** cannot be disabled at the same time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/M3mtJ4DhRCmxwVZxCMPVdg/en-us_image_0000002792863778.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=93EB26D4E9A1624D91E6FA93F80B1A12AB3C801D6975451732AA5818C3B59CC2)
2. When you have finished, click **Finish**. The entry code file is generated under **entry** > **src** > **main** > **ets** > **insightintents**. In the **insight_intent.json** file generated under **entry** > **src** > **main** > **resource** > **base** > **profile**, you can check the configuration of the created insight intent.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/oXbPJ_ioTkyf6G7NiBd2Bg/en-us_image_0000002792863776.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=F03A2151B7196DF627D45BFF8B578DACEF847CD8F71646AE25B6908BEA070C8D)
