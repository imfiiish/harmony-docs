---
title: "编译报错智能分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-compilation-error-analysis
fileName: ide-compilation-error-analysis
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:35"
---
# 编译报错智能分析

当DevEco Studio构建ArkTS工程出现失败时，CodeGenie仅能够对ArkTS语法相关的错误进行智能分析，提供错误原因及修复方案，帮助开发者快速解决编译构建问题。

在DevEco Studio 6.0.2 Beta1版本，编译报错修复的交互过程进一步优化，支持编辑区显示修改前后的差异点，以及开启自动编译验证。

从DevEco Studio 6.0.2 Release版本开始，编译报错智能修复能力使用的是HarmonyOS Act智能体。

从DevEco Studio 6.1.0 Beta2开始，不支持在编辑区点击Accept/Reject来接受/拒绝AI提供的修复方案；支持使用和切换模型。

#### 操作步骤

1. 如需开启编译报错智能分析和自动修复，进入**File > Settings**（macOS为**DevEco Studio > Preferences/Settings**）**> CodeGenie****> General**页面，勾选**Enable AI****auto-fix for build errors**和**Allow AI to modify local files for auto-fix**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/rAGLOEM9QOCwohU_-2ao0A/zh-cn_image_0000002821743451.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=E36DF228B6B27A1183FAF5EC5277FDF8A5E3583B7BF728012F51D0DD80EFFC77)
2. 当ArkTS工程出现构建报错时，点击报错信息后方**Add To Chat**图标，CodeGenie将自动引用构建报错信息。
  开发者可在输入框中选择对当前报错修复任务进行补充指令，帮助开发者进行定制化修复，使修复更准确，如“当前工程为API 24工程，注意兼容性”等，点击或回车发送对话后，CodeGenie会分析该报错及开发者输入信息，并提供可能的错误原因，针对语法错误问题将参考开发者诉求，提供恰当的修复方案。
  若弹窗提醒"Please sign in to access DevEco CodeGenie"，请先登录CodeGenie后，再次点击**Add To Chat**图标查看解决方案。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/DwljnFUVQCqaMgjMsYMcnA/zh-cn_image_0000002821823455.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F7342C3D302357D50B1071F79CD0D3725FA85BACABE0894C80DB92E0DFBBB32)
3. CodeGenie提供的修复方案被自动应用到代码中。
  - DevEco Studio 6.1.0 Beta2之前版本：
    - 点击编辑区Accept（或使用快捷键Ctrl+Shift+Y），确认和接受AI提供的修复方案；点击Reject（或使用快捷键Ctrl+Shift+N）拒绝。
    - 点击右侧对话框中的Accept All/Reject All按钮，接受或拒绝所有文件的修改；将鼠标悬浮在文件路径上，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/u7Bi2RhmRHa_Ymi0nzDsQw/zh-cn_image_0000002821823461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=8061FF9AAA368C753D7DBA89B7E82FC144339E0633ABB418B9CF8B8310B7071D)可接受或拒绝该文件的修改。
  - DevEco Studio 6.1.0 Beta2及之后版本：
    - 点击右侧对话框中的Accept All/Reject All按钮，接受或拒绝所有文件的修改；将鼠标悬浮在文件路径上，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/m4sgQLZfT7ubBwr3piX5pw/zh-cn_image_0000002793023512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6037403E464C167C027C8F3FD87890525760E9E7431786C37269046F265B6C6B)可接受或拒绝该文件的修改。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Gbdk7CGIRj63GHr57mHlbw/zh-cn_image_0000002793023508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=326AE3784244D2C0643B8713480164D59DAF45DB8034B1A9D3946F5A7ED84D53)
4. 点击**Run**编译验证，所需时间见提示，时间单位是秒。
  DevEco Studio 6.1.0 Beta2及之后版本，勾选对话问答结果中的**Auto Run**，或者Agent中**Auto Run**，开启自动编译验证开关。取消勾选Agent中**Auto Run**选项，关闭自动编译验证开关。
  DevEco Studio 6.1.0 Beta2之前版本，勾选对话问答结果中的**Automatically compile and verify without prompting**，或者**File****>****Settings****> CodeGenie >****General**中的**Allow AI to automatically run compilation verification during auto-fix**，开启自动编译验证开关。取消勾选**File****>****Settings****> CodeGenie >****Genera****l**中**Allow AI to automatically run compilation verification during auto-fix**选项，关闭自动编译验证开关。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/NtfUaHPbT9WrwVe0VgMAPA/zh-cn_image_0000002792863546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=28F00C0F1AFE6A0CF0A751D5F16289A16238FD8031460156CAC3BC9B60C6D58D)
