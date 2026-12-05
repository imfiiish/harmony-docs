---
title: "修改组件属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/modify-component-properties-0000002733287146
fileName: modify-component-properties-0000002733287146
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 卡片 > 自定义卡片编辑 > 事件配置"
updated: "2026-11-02 09:09:59"
---
# 修改组件属性

提供以下组件，可修改其部分属性

布局组件：横向、纵向、动态列表、堆叠。

基础组件：图片、文本、标签、图标、按钮、开关。

例子1：新增执行条件功能，当传入的数据为“red”时，标签的字体颜色就会变为设置的颜色“#f33c20”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/NR1dPh7IRpakos8M7ifixg/zh-cn_image_0000002763006683.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7A52CF296CFEF9C05CBDFBB35AEECF95D389CB1E4DB331AC8650E1E55668C05)

例子2：控制列表的显示与隐藏

通过点击红色按钮，控制列表属性的显示与隐藏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/do-psw5ESBKKFpRC6uHy8Q/zh-cn_image_0000002733447160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B1B792D6BB3A6D0AB3C0A7A53C66C9C0D799CF52949A11211EE7B6493B1F99D)

步骤：

1、在堆叠组件里放置两个按钮，使其重叠在一起。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/Hq6UFq77RAikEgf_EDbuqg/zh-cn_image_0000002733287284.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=E30D0C3F1F20A0844FF3447BB8AFC0A57633CF364EE61837A1395A2DA1D85059)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/F8TD7kmCTPeqp5iJP-ogYQ/zh-cn_image_0000002762846801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=C156E46577DB8BE1FEC6A9BEA28FEE454D9CED841B8C4ED48B242C58AA83F2B8)

2、给“收起”按钮（按钮-0）配置点击事件。

事件链：点击后把“收起”按钮隐藏、把“展开”按钮显示、把列表组件隐藏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/59CywYsKSgq3VGfJx94vjg/zh-cn_image_0000002763006685.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA9521CA74CAD73D87C56D7DEA04354F61E92E521CCD9189A30B4BDAA9A6D644)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/FpQ2lHU9QdaB_TESf8R6FQ/zh-cn_image_0000002733447164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D34892758C8DB55DBE4DB75BDA660DF56CE03A86B3C020794D0FE6B16D30ADB)

3、给“展开”按钮（按钮-1）配置事件

事件链：点击后把“展开”按钮隐藏、把“收起”按钮显示、把列表组件显示。再给“展开”按钮配置加载时事件，卡片加载时把“展开”按钮隐藏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/vndY5WCOQEym3SXrz4Df6A/zh-cn_image_0000002733287288.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=601BBE2341DFA37391C53FA1D6692954C49222C73099C349E16D35C7EB4C8682)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/-Mzd-MIkQ-yGosDmDW95kw/zh-cn_image_0000002762846807.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=23F9337EB4CE789B00E3C7C987F3C61917243BD216486BF8252BA05BEF33EB98)

这样就能实现点击按钮，控制列表显示与隐藏。
