---
title: "查看应用组件树"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-previewer-arkui-inspector
fileName: ide-hmos-previewer-arkui-inspector
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 使用多设备预览器运行应用"
updated: "2026-11-28 01:35:51"
---
# 查看应用组件树

开发者可以在多设备预览器中从运行模式切换至预览模式，实时查看当前应用所对应的组件树，并支持跳转至对应代码，快速分析定位UI界面存在的问题。

预览模式支持的功能包括：

- 在组件树上选择组件，UI界面自动框选对应组件，属性列表显示当前组件的属性信息。
- 在UI界面点击选择组件，组件树对应组件变化为选中状态，属性列表显示当前组件的属性信息。
- UI组件源码跳转，选中UI组件后点击源码跳转按钮即可跳转至源码位置。

#### 使用约束

- 跳转代码需要启用源码行跳转功能，启用方法请参考UI组件源码跳转。

#### 操作步骤

1. 点击多设备预览器界面下方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/TW-SlQywT7mnPvFPEWHQuQ/zh-cn_image_0000002791840982.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=AED34E078BCE907733839D2D5CFA87DDCC7DBF20D9D8408033C99E9541F6D011)图标进入预览模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/0nGcFC74S3uRrs2H9KzI_g/zh-cn_image_0000002792000952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=E874F467CAC0960E2F1A7B67B24DE627C3ED6BC4792550D14E5151C33C90A164)
2. 在预览界面中可以查看当前页面的组件树和各个属性，支持组件搜索，展开和折叠组件树。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/0M--Up0nQGGkSLTpXlMIIA/zh-cn_image_0000002820680917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9128767212BD9CA296DBAF71A902C57E15DEB4FAE96E250D4F46BE4BB6E7054)
3. 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/RFT8ABqdSrOxkJ3xkH7LBw/zh-cn_image_0000002791840986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F23F2B445D0006B8DAC52515E640E9C7B07E663A7255F8AEA5D7A9B850556B96)图标，勾选显示统计数据，可显示组件树节点信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/HaumKJLwSt-8aYb1eIHtGA/zh-cn_image_0000002820720921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3704DC6288F169084B25B94A9BFEF9C09E9B5BFA43A316B6F31D4F48C201A339)
4. 选择要进行源码跳转的UI组件，在组件属性详情面板显示源码跳转链接，点击链接即可跳转到UI组件源码位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/GofWhssAT9ePqZgYpdgWaQ/zh-cn_image_0000002820720919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F00E3060358A3E73D7E2B6777763A90F6533F968824A1628883D3E03FECD0E3C)
