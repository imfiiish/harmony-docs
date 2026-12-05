---
title: "添加Ability"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-add-new-ability
fileName: ide-add-new-ability
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理"
updated: "2026-11-28 01:33:53"
---
# 添加Ability

Ability是应用/元服务所具备的能力的抽象，应用的一个Module可以包含一个或多个Ability，元服务仅包含一个Ability。应用/元服务先后提供了两种应用模型：

- FA（Feature Ability）模型： API 7开始支持的模型，已经不再主推。
- Stage模型：HarmonyOS 3.1 Developer Preview版本开始新增的模型，是目前主推且会长期演进的模型。在该模型中，由于提供了AbilityStage、WindowStage等类作为应用组件和Windows窗口的“舞台”，因此称这种应用模型为Stage模型。
  Stage模型包含两种Ability组件类型：
  - UIAbility组件：包含UI界面，提供展示UI的能力，主要用于和用户交互。详细介绍请参见UIAbility组件概述。
  - ExtensionAbility组件：提供特定场景的扩展能力，满足更多的使用场景。详细介绍请参见ExtensionAbility概述。元服务暂不支持使用ExtensionAbility组件。

#### Stage模型添加Ability

#### 在模块中添加UIAbility

1. 选中对应的模块，单击鼠标右键，选择**New > Ability**。
2. 设置Ability名称，选择是否在设备主屏幕上显示该功能的启动图标，单击**Finish**完成Ability创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/v4NT7nwzSgWkYvLjQ6ujcg/zh-cn_image_0000002792864004.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BF8A4E1D571CD490283F95A4055DB4E1BA03AADE5434EB5FD65A136AC7BE662)

#### 在模块中添加Extension Ability

从DevEco Studio 6.1.0 Beta2版本开始，支持在API 23及以上Car设备工程的模块中添加RemoteNotificationAbility。

从26.0.0版本开始，支持在API 26.0.0及以上工程的模块中添加Agent、AgentUI。

1. 在工程中选中对应的模块，单击鼠标右键，选择**New > Extension Ability**，选择不同的场景类型 。当前仅Application工程支持创建Extension Ability。
  - 若创建的模块类型为HAP，支持创建如下Extension Ability：
    - EmbeddedUIExtensionAbility：用于提供跨进程界面嵌入的能力。
    - BackupAbility：用于提供备份及恢复应用数据的能力。
    - WorkScheduler：用于提供延迟任务的相关能力。
    - RemoteNotificationAbility：用于提供获取场景化消息数据和生命周期销毁的回调的通知能力，当前仅支持在Phone、Tablet、2in1、Car设备中使用。
    - Driver：用于提供驱动相关扩展框架。仅在当前工程的设备类型只含有2in1设备时，支持创建该类型。
    - Agent：用于提供智能体扩展的能力。
    - AgentUI：用于提供接入端侧Agent UI界面显示的能力。
  - 若创建的模块类型为HAR或HSP，支持创建以下两种Extension Ability：
    - EmbeddedUIExtensionAbility：用于提供跨进程界面嵌入的能力。
    - WorkScheduler：用于提供延迟任务的相关能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/sFI5OJE3SMaV5hAkbrVSJQ/zh-cn_image_0000002793023964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBE48EFFB1A2400FCE42F423F95B63D8429DC41043E4ECC95F5DBF2F1B32D4F9)
2. 设置Ability名称，单击Finish完成Extension Ability创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/2p0u50S3TOmMVh4Hs-bFfw/zh-cn_image_0000002821743907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BA7D6F6AF11D4AD5BC8579457EBC72BE7F542A7F6998773DBC9C558713A6275)

#### FA模型添加Ability

#### 创建Particle Ability

1. 选中对应的模块，单击鼠标右键，选择**New > Ability**，然后选择对应的Data Ability/Service Ability模板。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/2_kS1EMCQq2jait6_4OrCA/zh-cn_image_0000002821823911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=11CF6CFEAC4353A8DD21975930B502D494EB7326A9705DD83929E88A1BF63635)
2. 根据选择的Ability模板，设置Ability的基本信息。
  - Ability name：Ability类名称，由大小写字母、数字和下划线组成。
  - Language：该Ability使用的开发语言。
3. 单击**Finish**完成Ability的创建，可以在工程目录对应的模块中查看和编辑Ability。

#### 创建Feature Ability

1. 选中对应的模块，单击鼠标右键，选择**New > Ability**，然后选择对应的Page Ability模板。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/b0As-QhESAChwxESg-FgRA/zh-cn_image_0000002821823909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=30B995E61E45731819737DF26F3E4B72A1D2923CB769DC949D958997C02D6772)
2. 根据选择的Ability模板，设置Ability的基本信息。
  - Ability name：Ability类名称，由大小写字母、数字和下划线组成。
  - Launcher ability：表示该Ability在终端桌面上是否有启动图标，一个HAP可以有多个启动图标，来启动不同的FA。
  - Language：该Ability使用的开发语言。
3. 单击**Finish**完成Ability的创建，可以在工程目录对应的模块中查看和编辑Ability。
