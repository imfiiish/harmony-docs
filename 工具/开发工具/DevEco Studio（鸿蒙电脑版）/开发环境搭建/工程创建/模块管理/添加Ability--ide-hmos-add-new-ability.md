---
title: "添加Ability"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-add-new-ability
fileName: ide-hmos-add-new-ability
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 开发环境搭建 > 工程创建 > 模块管理"
updated: "2026-11-28 01:36:07"
---
# 添加Ability

Ability是应用/元服务所具备的能力的抽象，应用的一个Module可以包含一个或多个Ability，元服务仅包含一个Ability。应用/元服务先后提供了两种应用模型：

- Ability组件：包含UI界面，提供展示UI的能力，主要用于和用户交互。
- ExtensionAbility组件：提供特定场景的扩展能力，满足更多的使用场景。

#### 在模块中添加Ability

1. 在工程目录选中对应的模块，单击鼠标右键，选择新建 > Ability 。
2. 设置Ability名称，单击确认完成创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/a997xFzWQoOkDFskSJGmEA/zh-cn_image_0000002791841142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C948D10BEEAB3B13DE2AFCF6A9499EE339BC0BDDBC1E48519B313839352DF4D9)

#### 在模块中添加Extension Ability

1. 在工程中选中对应的模块，单击鼠标右键，选择新建> Extension Ability，选择不同的场景类型 。
  - Accessibility：用于提供辅助功能业务/无障碍能力。
  - InputMethod：用于提供输入法功能业务的能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/FOUdUys2R52X9nD0Y4IvAA/zh-cn_image_0000002820721083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=59F589420944DAA6798AE7387F7627C5D8AACE2189E3EBFC7A7D24F0F3BC7730)
2. 设置Ability名称，单击确认完成Extension Ability创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/nkdwK2-zRpqO5ztPyjt_-w/zh-cn_image_0000002792001116.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB9B90AA5976617BEA2FF098D5172FEFD237E081AB8E4A1CD3600B966556ED33)
