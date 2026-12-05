---
title: "自定义智能体（Agent）配置和调用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-use
fileName: ide-agent-use
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 自定义智能体配置"
updated: "2026-11-28 01:32:56"
---
# 自定义智能体（Agent）配置和调用

从DevEco Studio 6.0.1 Beta1开始，CodeGenie支持用户添加模型和自定义Agent，增强AI问答能力，提升AI辅助编程和分析能力。

从DevEco Studio 6.0.2 Release（6.0.2.646）开始，支持智能体切换模型和配置三方模型。

#### Agent配置

1. 可以通过如下两种方式进入Agent配置页面。
  - 点击界面右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/AfsM5O8YS7aIIi3Tpj1cIg/zh-cn_image_0000002793023144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEDAC4DCD3F49F6AA3AB06343E090E3F94F3F19797A23FA9F338AA2D8261294A)按钮或者点击界面右上方Settings![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/wNy3sAnmTtuBNeq7yawYZw/zh-cn_image_0000002821823099.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=77DD351C7B63068AAB9614310DE5E70EBAB2FEF282F620BB22DCEF4DED810097)按钮，选择Agent。
  - 在输入框左下角下拉框选择Create Agent。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/EAnhatJzSUK0eagvnOa2CQ/zh-cn_image_0000002793023152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB42703EA34FBB446F8D836035A271666C00EEC011785E8D02A91FEE02F584A6)
2. 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/5PCwMR35Rvmv9kQCWjRAEQ/zh-cn_image_0000002821823107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=70B46A4E2E96137E72C3E340B781A9AB65FE64F9E747496B6A4C8BB018B39687)按钮，填写自定义Agent的相关信息。点击**Add**，将创建自定义Agent。
  - Name：必填，自定义Agent的名称。
  - Prompt Description：可选，自定义Agent的提示词。
  - MCP Tools：可选，添加MCP工具，具体请参考MCP配置。
  - Built-in Tools：可选，内置工具，包含File Manager、Terminal、Compile and Build、Web Rag、To Do、Skill、UI Verification，默认开启。
    | 工具名称 | 说明 |
    | --- | --- |
    | File Manager | DevEco Studio 6.0.2 Beta1新增。开启后，支持读写本地的代码文件。 |
    | Terminal | DevEco Studio 6.0.2 Beta1新增。开启后，在CodeGenie对话框执行命令时可自动拉起Terminal终端。 |
    | Compile and Build | DevEco Studio 6.0.2 Beta1新增。开启后，支持编译与构建项目。 |
    | Web Rag | DevEco Studio 6.1.0 Beta2新增。开启后，支持在问答过程中检索鸿蒙相关的资料，提升答复准确性。 |
    | To Do | DevEco Studio 6.0.2 Release（6.0.2.646）新增。开启后，支持把一个复杂任务拆解成多步执行，帮助CodeGenie聚焦任务，避免遗忘任务，提升答复准确性。 |
    | Skill | DevEco Studio 6.1.0 Release（6.1.0.830）新增。开启后，支持在自定义智能体中使用配置的Skill。 |
    | UI Verification | 26.0.0 Beta1新增。开启后，支持通过自然语言描述测试步骤，自动在HarmonyOS设备上执行UI操作并验证结果。 从26.0.0 Beta2版本开始，支持折叠、展开特性，适用于双折叠/阔折叠/三折叠的模拟器；以及支持动态效果分析（如视频是否正常播放、是否出现弹窗）。 |
  - Select Model：必填，选择需要使用的模型，具体请参考模型（Model）配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/6bk3i6PPS-GfxCSK0FBF8Q/zh-cn_image_0000002821743107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C86E6EAFDF8EDED12AF927EAE2D7C0CF67700BCF565E7C9AACFCD37EF922274)
3. 在**All Agents**下展示所有智能体。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/ThyAjI3iTwOS9GfGNqYtvQ/zh-cn_image_0000002821743105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F2CF279460FD8947CFC6A83248DD7A2E231F4D8DBA8792111CE210F7766100F)
4. 设置自动执行开关和白名单列表。
  - Auto Run：DevEco Studio 6.0.2 Beta1新增，内置工具（命令行工具除外）和MCP工具被调用过程中，自动执行的开启开关。开启时，工具被调用可自动执行和输出内容；关闭时，工具被调用需开发者授权。默认关闭。
  - AllowList：DevEco Studio 6.0.2 Beta1新增，白名单列表，开启Auto Run后，白名单中的命令同样会自动执行。点击Enter Command中输入命令，点击Add可将命令添加至白名单列表；点击命令后×，可将命令从白名单列表中删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/W5coDq0zQE-BHmaFRuK8AQ/zh-cn_image_0000002793023154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=03707A2A796D59C4E9C8D1459194FA845936A97DC9FA708CA74465565C32AEDB)
5. 选择自定义智能体后，开发者可以切换模型，包括内置模型/默认模型（deepseek-v4-flash、glm-5.2）和三方模型（如deepseek-v4-pro）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/gB_Qquk6Rc6-y8VdmjzqGg/zh-cn_image_0000002792863184.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6563EA7E113ADB84A118D4E85FE97AE3AFB1E74CD606981639CAA0CB3B9E27FF)
6. 点击置灰的三方模型会跳转到Service Provider配置界面（如**deepseek-chat**），填写**API Key**字段即可添加模型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/3LUfKzeiTNGbVh1TgO2zbw/zh-cn_image_0000002793023148.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=59C85BF7383E332BA08F115B1D5BD347749917353ED8FA1D1CCBFBFCAF0AD7FB)

#### Agent调用

1. Agent配置完成后，可以通过如下两种方式开启调用：
  - 在对话区域输入"/"调出命令，选择自定义的Agent（如figma2code）。从DevEco Studio 6.1.0 Beta2开始不支持。
  - 在输入框左下角HarmonyOS Ask处下拉框中选择自定义的Agent（如figma2code）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/0ElhxO2sQ8WLbjRWI1HeGA/zh-cn_image_0000002821823093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6C75688ED1E533B35B7EB9494E41B9F4224E94F06E0DF81A82B7787672F283E)
2. 选择自定义Agent后，在右侧可以切换模型，默认使用配置Agent时添加的模型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/-ubp5t1bSjqQUOwZYNecUg/zh-cn_image_0000002821823097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E8826760A273A76AD03FB59211A1E0DA64A72406C0D638E9DFD9E1D4274ECF7)
3. 根据业务需要，进行智能问答、代码生成、代码智能解读等，CodeGenie将会调用自定义Agent和选择的模型生成内容。
