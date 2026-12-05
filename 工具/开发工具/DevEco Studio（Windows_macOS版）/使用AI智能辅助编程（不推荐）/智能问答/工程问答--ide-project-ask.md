---
title: "工程问答"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-project-ask
fileName: ide-project-ask
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 智能问答"
updated: "2026-11-28 01:33:10"
---
# 工程问答

从DevEco Studio 6.1.0 Beta2 版本开始，CodeGenie 新增工程问答能力。工程问答能够基于当前本地工程进行代码理解与分析，帮助开发者快速完成代码检索、定位和解读等工作。系统可自动分析工程结构，精准定位文件、类、函数、变量、常量、UI 元素等代码实体，并针对开发者提出的问题给出准确回答。

从26.0.0 Beta1版本开始，对于HarmonyOS应用开发相关问题，工具会自动检索HarmonyOS应用开发文档，提升问答的准确性，以及在同一会话中，支持多轮对话，实现深入问答。同时，支持在工程问答时调用MCP Market工具，问答时可自动调用相关MCP工具，实现更多功能；支持调用LSP（Language Server Protocol，语言服务器协议）工具，进行代码查找和引用查找；支持ArkTS和C++代码语义检索能力，用于跨文件、跨模块的代码搜索，有效提升查全率和准确率。调用MCP工具、LSP工具、开启语义检索的操作和示例如下。

#### 调用MCP工具

1. 点击界面右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/9pXM33ruRQSwgYDRIg5mcA/zh-cn_image_0000002821823493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=795B522FF595B4F96136144D94421F11279FC0F8037CE6402C5C77EF08D3875F)按钮，或者点击界面右上方Settings![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/eWll5Q_ORKOBHz_lnhGy4A/zh-cn_image_0000002792863580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=936F5F08A4B0CAF552CE39D337E374D0983A366CDF5B53CE66D2A7F33CBF8B38)按钮，选择MCP > MCP Market。
2. 添加和开启所需的MCP工具。
3. 返回到CodeGenie首页，在对话区域输入“/”，在弹出的菜单中选择“Project ”，输入所需的描述，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/iZAUqsULQSK8Sgb7dQmOJg/zh-cn_image_0000002793023552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=07A89B79C8A9B81242C9FCD2B03758ADD30896CE3AE27954EFE8A263C196DA9D)发送后等待回复。

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/yeUWzJqMSIOG_CHVbAY_vw/zh-cn_image_0000002821823501.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A2F584BC58662AACEBFC04709B51C7A7EA1493F9F2CD4893ED7BACF300CC5C4)

#### 调用LSP工具

在对话区域输入“**/**”，在弹出的菜单中选择“**Project**”，输入所需的描述，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/Mqc_VtUqTGqPyQkeJghwTA/zh-cn_image_0000002792863588.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CB841848F3BCC2EEF2692494B6442812D3F63F93C0C2191ADEE19447B3D3809)发送后等待回复。

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/u-lupYDPQvqZ2GRBulUjOw/zh-cn_image_0000002821743489.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EA8908AC0AF680FDBDA09D703FEBC27A21B71EC1E716C35EF67A9001FDA9332)

#### 语义检索

1. 在菜单栏点击File > Settings...（macOS为DevEco Studio > Preferences/Settings） > CodeGenie > General，勾选Project Semantic Index下的Enable选项。
2. 点击Apply或点击OK，开启语义检索功能。
3. 在对话区域输入“/”，在弹出的菜单中选择“Project ”，输入所需的描述，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/hsFoHAaOQSK1kA6DFytHUw/zh-cn_image_0000002793023558.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D67B42D0FE6E1913B38BBF942D63887228A302442BF4EEADE8F765C646258E3)发送后等待回复。

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/eZvdYBa0QBq51gw9Ov7j9A/zh-cn_image_0000002821743497.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=662919EF0ACC1A435E40AD5940636D57845F275D918679BA44D1222E8D3F2576)
