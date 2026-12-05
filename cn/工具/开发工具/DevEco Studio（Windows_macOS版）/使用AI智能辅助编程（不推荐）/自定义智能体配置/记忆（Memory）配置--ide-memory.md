---
title: "记忆（Memory）配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-memory
fileName: ide-memory
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 自定义智能体配置"
updated: "2026-11-28 01:33:27"
---
# 记忆（Memory）配置

#### 功能介绍

从 DevEco Studio 6.1.0 Beta2 版本开始，CodeGenie搭载长期记忆功能，在应用开发过程中，会学习和提取个人偏好、项目细节等有价值的信息，进行主动记忆或自动记忆。伴随开发者的持续使用，逐步形成覆盖开发者信息、项目场景、问题沉淀的全域记忆体系。在长期交互中，记忆也会随时间更新。

依托这一核心能力，CodeGenie能够精准理解和生成符合开发者需求的代码、回答等，与开发者实现更高效的协作。

#### 基本概念

- 主动记忆：开发者要求CodeGenie记住输入的内容，CodeGenie会保存这些信息。
- 自动记忆：自动提取对话中有价值的信息，记录任务执行进度，随时间推移学习开发者的编码风格和项目细节等。

#### 使用约束

- 当前仅自定义Agent和HarmonyOS Act智能体支持长期记忆检索和生成。其中HarmonyOS Act智能体从26.0.0 Beta1版本开始支持。
- 当CodeGenie记忆与规则（Rules）发生冲突时，以规则为准。
- Mac(64-bit)架构的MacOS操作系统不支持记忆能力。

#### 操作步骤

1. 点击界面右上方Settings![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/QJEn_pWpQ_eTPQgiYbeQug/zh-cn_image_0000002793022846.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=8926C4D252B216251E04461783041D2E4007E4F8F9ADDEA10A694D995745FD25)按钮，选择Memory，进入配置页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/Ba3_mEVVT722tDVHd73ORg/zh-cn_image_0000002821822789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=87DF679AC0EFA09E36D3906294E3C60B13C70758B9687FC347B95714F67B6EEE)
2. 点击Memory后开关，开启和关闭记忆。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/nlgNo7hFTXSMDLvPJAAooQ/zh-cn_image_0000002821822793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CC567D850B5F4FD593B4BA6E29BF720448D7A1C9D0005A4270055E5A3AE3F30)
3. 在Memory List（记忆列表）下展示所有记忆，包括Global（记录用户相关信息）、Project（记录项目相关信息）。将鼠标悬浮在记忆上会显示具体信息，以及出现编辑、删除按钮，方便开发者管理记忆。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/tlY1vJRnTNipOMyWL5F5BA/zh-cn_image_0000002821742783.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB459BA2690B7A851B4DD3CED6CFADBC3732E8A6124ABB7277803871955E6467)
