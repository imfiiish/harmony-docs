---
title: "创建意图框架"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-intent
fileName: ide-insight-intent
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理"
updated: "2026-11-28 01:34:02"
---
# 创建意图框架

DevEco Studio支持创建意图框架，帮助应用理解用户意图，并提供相应的服务和体验。

#### 使用约束

- 支持API 11及以上工程创建意图框架；
- 仅支持在Stage工程的HAP模块中创建意图框架。

#### 使用方式

1. 选中模块或模块下的文件，右键单击**New > Insight Intent**，进入意图框架配置界面。
  - Intent domain：意图垂域。
  - Source entry name：意图框架入口代码文件名。
  - Intent Settings：意图配置。以MusicDomain为例：
    - PlayMusic：开启/关闭PlayMusic意图能力，实现播放歌曲（指定一首）。默认需要关联UIAbility，可在Ability name中下拉框选择需要关联的Ability能力。
    - PlayMusicList：开启/关闭PlayMusicList意图能力，实现播放歌单（指定一整个歌单）。默认需要关联UIAbility，可在Ability name下拉框中选择需要关联的Ability能力。
    PlayMusic和PlayMusicList不支持同时关闭，请至少开启一个意图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/E9rE6RDgTfysIXd_Tturzg/zh-cn_image_0000002792863778.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=02D902BE65379285E915EAB879624C1AFF96A680EA5DAA0A5B7C27A87A4117B1)
2. 点击**Finish**，完成意图框架创建。此时将在**entry > src > main > ets > insightintents**目录下生成入口代码文件；在**entry > src > main > resource > base > profile**中，生成**i****nsight_intent.json**文件，可在该文件查看当前意图框架配置的相关信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/8o_8f9MASfGq2CKrtOXPPQ/zh-cn_image_0000002792863776.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=5520FA5F373A5BBC3B18A1009D325067B587610341F14E9F4763320E6060EB59)
