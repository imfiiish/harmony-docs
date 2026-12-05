---
title: "代码实时检查及快速修复"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-realtime-check
fileName: ide-hmos-realtime-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查"
updated: "2026-11-28 01:35:58"
---
# 代码实时检查及快速修复

#### 实时检查

编辑器会实时地进行代码分析，如果输入的语法不符合编码规范，或者出现语义或语法错误，将在代码中突出显示错误或警告，将鼠标移动到错误代码处，会提示详细的错误信息。

#### 代码快速修复

鸿蒙电脑DevEco Studio支持快速修复能力，辅助开发者快速修复ArkTS、C++代码或资源文件问题。

**查看告警信息：**点击编辑器底部![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/R-lcl46SRiqRmcnjcUDDUA/zh-cn_image_0000002820680979.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CC343174ABAF449DCFC376CA08FEF0E606C5F363281F15B16BC59B010AB977C)图标，打开问题工具面板。双击对应告警信息，可以查看警告的具体位置及原因。

**快速修复：**将光标放在错误警告的位置，可在弹出的悬浮窗中查看问题描述和对应修复方式。单击**更多操作**可查看更多修复方法，或是当页面出现灯泡图标时，点击图标并根据相应建议，实现代码快速修复。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/_SR2INI4RpiCjWDWLGcl-Q/zh-cn_image_0000002820720983.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B686A9EF4F4B8CF5A007F1C887841D236123027DD082D1898F171EFF13DD06E2)

#### ArkTS代码快速修复使用演示

下面通过示例展示ArkTS代码中快速修复功能的使用方法。

- 光标悬浮在未引入的变量处，点击灯泡图标，在下拉菜单中选择Add import from XXX，完成导入语句补充。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/u6jPcKbpSyiNa7r-jzb04w/zh-cn_image_0000002791841046.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4AC37B011E22B6BCFAA6C2D36F60B6D132287430D42F86E3144E8E85590CDC1)
- 光标悬浮在拼写错误的变量名处，点击灯泡图标，在下拉菜单中选择**Change spelling to XXX**，自动修复拼写错误。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/xcZKY-4gQaG0W9c-yjuL_A/zh-cn_image_0000002820680981.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=596F90BEBA3AFD3C7540B52046A1CE60E6A3FAF57F3C1ACA7B80351EFB5BF7D4)

#### .json5文件快速修复使用演示

- 在模块级build-profile.json5文件中，当输入错误的apiType时出现快速修复提示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/sCaCORqsQsK3XqdMJ46_vw/zh-cn_image_0000002791841048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=8071D4C7595A72251B855EBADB0997B1F17C46F9D85CD4AB0A0A1B1FA6F2CA3C)
- 在工程级build-profile.json5文件中，当输入错误的**compatibleSdkVersion**版本时出现快速修复提示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/7uUb91IfS8qzywV3LjHDHg/zh-cn_image_0000002791841044.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7193FBF448237157437ABEB082A87C38150DB24CC479D6F9BE4CC6809272AA5)
