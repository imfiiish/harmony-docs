---
title: "代码实时检查及快速修复"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-realtime-check
fileName: ide-realtime-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查"
updated: "2026-11-28 01:33:33"
---
# 代码实时检查及快速修复

#### 实时检查

编辑器会实时地进行代码分析，如果输入的语法不符合编码规范，或者出现语义语法错误，将在代码中突出显示错误或警告，将鼠标放置在错误代码处，会提示详细的错误信息。

对于ArkTS代码，从DevEco Studio 4.0 Release版本开始，当compileSdkVersion≥10时，编辑器代码实时检查支持ArkTS性能语法规范检查。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/djJArPrbTnWzNpV8atA7rw/zh-cn_image_0000002792863074.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=75F0FE68C96B83D13E752A98B81D9CC66A83259E264B2D833500357AD4E03887)

当前compileSdkVersion≥10且arkTSVersion≥1.1（默认）时，ArkTS严格类型检查支持实时检查。

对于C/C++代码，可通过内置的Clang-Tidy或自定义的Clang-Tidy对代码进行实时检查，实时检查前需完成选项配置，配置操作请参考[Clang-Tidy代码检查（C/C++）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-clang-tidy)。

#### 代码快速修复

DevEco Studio支持代码快速修复能力，辅助开发者快速修复ArkTS或C++代码问题。

**查看告警信息：**使用双击**Shift**快捷键打开文件查询框，输入**problems**打开问题工具面板；双击对应告警信息，可以查看告警的具体位置及原因。

**快速修复：**将光标放在错误告警的位置，可在弹出的悬浮窗中查看问题描述和对应修复方式；单击**M****ore actions**可查看更多修复方法。或是在页面出现灯泡图标时，可点击图标并根据相应建议，实现代码快速修复。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/BcHZUG1rRA-5Ll2alMCF0w/zh-cn_image_0000002821742983.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=708A0503A8E28FE3ECDB4D3269927B444BF8C1C0D0F7971D3939818DAAEF21E6)

**C++快速修复使用演示**

下面通过示例展示C++代码中快速修复功能的使用方法。

- 光标悬浮在switch表达式的条件变量处，点击灯泡图标，在下拉菜单中选择Create missing switch cases，完成缺失的case条件补充。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/DGrliY0-Sz61Rw5uwGg24g/zh-cn_image_0000002821822987.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD88CFA81F32B88EA9FBE1DDDC3674BFCDF3403C4AE82B6E26982FE9E4585913)
- 点击构造函数名称，左侧出现红色灯泡后，点击灯泡图标选择Create new constructor 'xxx'生成构造函数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/rrfXuPmwS5KEXU1KBXeYUg/zh-cn_image_0000002793023036.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=005A1F640B6748F51C27832D51932E10BB9E426BBD7D194188DD2D13AD83FBC4)
