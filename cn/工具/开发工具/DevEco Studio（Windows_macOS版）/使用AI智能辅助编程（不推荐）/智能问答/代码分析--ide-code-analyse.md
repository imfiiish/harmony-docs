---
title: "代码分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-analyse
fileName: ide-code-analyse
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 智能问答"
updated: "2026-11-28 01:33:20"
---
# 代码分析

CodeGenie支持在**对话框中**输入对代码段和代码文件分析要求，帮助开发者快速理解代码逻辑、代码功能、技术细节和潜在问题等，提升开发效率。

DevEco Studio 6.0.2 Beta1之前版本，分析代码文件时需要通过**Files**入口选中文件；分析代码片段时，选中代码段后需点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/Zl3UFZuvRqWGHcHVcWLiXQ/zh-cn_image_0000002792862524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=61157C391DAA5D9816BFDE31334B03FE94DD296813CEEF0FF4EF200ED529FF49)图标开启光标上下文功能。

在DevEco Studio 6.0.2 Beta1版本，分析代码文件时，支持在对话框输入要分析的代码文件或直接分析当前文件；分析代码片段时，选中代码段后直接分析，无需开启![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/cMrzQFFmQ7GNJ13q7jboxw/zh-cn_image_0000002821822427.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=76E2D87200D7B8B3BBCB421B073D1A367EE6C7E08A4A0066E043285923793103)图标。

从DevEco Studio 6.0.2 Release版本开始，使用HarmonyOS Ask智能体分析代码文件。

1. 选择HarmonyOS Ask智能体，在对话框中输入“/”，点击Project。
2. 在对话框输入@符号选择Files，或点击@Add Context > Files，或在对话框输入文件路径，指定需要分析的代码文件。未指定代码文件时，分析当前代码文件。
3. 在对话框输入描述，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/ox3KpTLCSUaOp3pKbuvxzg/zh-cn_image_0000002792862520.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=35F78A2D80A2D415A4ED3675B09164A539880A4A2B5A96DF31B871B3851D59CC)发送后等待回复。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/YrazQX3STw23Jj8adFL20g/zh-cn_image_0000002821742435.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1DEB9AB885E4C61F7E3067F993561DD2BF7888690EA1D2AE2F7781A454E1397)
