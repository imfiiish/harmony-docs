---
title: "代码修改"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-modify
fileName: ide-code-modify
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 智能执行"
updated: "2026-11-28 01:33:10"
---
# 代码修改

CodeGenie提供代码修改能力，在**对话框内**输入需求描述，生成符合要求的代码，提升代码质量与开发效率。

在DevEco Studio 6.0.1 Beta1和Release版本，生成的代码与原文件代码可快速对比和采纳。

从DevEco Studio 6.0.2 Beta1开始，生成的内容直接被应用到代码文件中。

从DevEco Studio 6.0.2 Release开始，代码修改使用的是HarmonyOS Act智能体。

操作步骤

1. 选择HarmonyOS Act智能体，在对话框输入@符号选择Files，或点击@Add Context > Files，或在对话框输入文件路径，指定需要分析的代码文件。未指定代码文件时，分析当前代码文件。
2. 在对话框输入描述，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/1SweaDaQRhOR2ihM0eNZig/zh-cn_image_0000002793023314.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A14D03D9A21F4C77C7491EA8E4AF2B155D3318B27DE9B35BEFAB456A6191434)发送。
3. 在问答区域的Changed Files可以查看被修改的文件；点击Accept All/Reject All按钮，接受或拒绝所有文件的修改；将鼠标悬浮在文件路径上，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/75MY7mXyQdaPNaD-oRiYZQ/zh-cn_image_0000002821743257.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DC4BC4297D1B3C07303608525499F4BA467245E75CE1AE3326308C1CF779504)可接受或拒绝该文件的修改。
4. 点击问答区域中Run，可以编译验证；开启Auto Run开关，可以进行自动编译验证。Auto Run更多描述可参考Agent配置。

**示例**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/5UVvECkJTxOeokxqiBsVRQ/zh-cn_image_0000002821823255.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EFD029C83F8940349EDE143CFC4418840A1088C7B88871AFADDF1143616561E)
