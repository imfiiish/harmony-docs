---
title: "选项组组件用法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/choice-group-component-0000002733287152
fileName: choice-group-component-0000002733287152
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 卡片 > 自定义卡片编辑"
updated: "2026-11-02 09:09:45"
---
# 选项组组件用法

选项组（DualSelect）是容纳选项（DualSelectItem）的容器。

一、选项组的选项个数允许设置固定个数和绑定变量。

1、固定个数

新建的选项组默认包含三个选项，可为选项“选中时”、“未选中时”状态分别设置不同样式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/lVx8RGabQDqlRnrpWBGShw/zh-cn_image_0000002763006713.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B6CA26DAC3821FB5A8B09E11B40515CE3359220079D1E4592AEFCDFB94BE8EF)

选中选项组，可对选项进行拖动排序、新增选项、编辑选项和删除选项，也能点击画布中复制按钮，复制单个选项。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/GBqiO1rgTI2oMX0LM6Ymqw/zh-cn_image_0000002733447186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D953E79DCE887E2D558B8C518B87E06A3C8CFADC8C26CAA5B177EB0209AD246)

点击编辑按钮，对单个选项进行配置。左侧带红色*号的为必填项。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/RUmTthxSTw-REBi1ITSa3w/zh-cn_image_0000002733287310.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=A989DDD3B80FD04336B726BF59855BAEE201E96BA9C8929847F6A0C2CDCE1AFA)

2、绑定变量

与列表组件相似，可以给选项组绑定数组变量，来遍历生成选项，此时每个选项的选中时、未选中时状态样式是一致的。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/dqXXyUrlRlCAx77ZB4PM_w/zh-cn_image_0000002762846831.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=43F8810806CA91D828F6BDA933BC79193E920A0891FEB9EB640FE4CCEBA0B5AF)

二、功能介绍

1、选项类型：

提供单选和多选两种类型，在单选模式下，如果设置多个选项为选中（选中状态时值为true），卡片加载后只有最后一个选中状态选项生效。

2、提供水平和垂直两张排列方式，根据需求自由设置水平和垂直的对齐方式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/ZsGC5cnCTliIKGGIl1P-tQ/zh-cn_image_0000002763006719.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=C293640351AE205964CA02AE5CFD5F635D0E85E541A81B3F49EF9671F11EEF2F)

3、可交互

选项可交互功能绑定布尔类型的变量，或者设置默认的布尔值。为false时，选项会有禁用状态样式，如上图中的标题二选项，此时点击选项不能选中，也不能取消选中。

4、选项描述为当行文本，超出部分自动省略。

三、演示案例

预期效果：选择大熊猫，默认文本变为对大熊猫的种类（科）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/-2WGyP2HScGM0IWmeJVM2g/zh-cn_image_0000002733447192.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=209321B3537F0066AAD219A45724AD0CBFAA3424B155928B5862BE4BCB7F6152)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/2kqOZzoVQl6rntF456kz8w/zh-cn_image_0000002733287314.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=37A9637507C3D908B47B5C55828B6A8C00819C0023C1CA9EDFAB537E9181E511)

步骤：

每新建一个选项组组件就会生成一个组件变量，变量名与选项组组件的id相同，变量类型为字符串。这个变量用来存储已选中选项的选项值。

对选项进行配置，选项名称动物名称，选项值设为对动物种类（科）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Ghn_EODTSK2-9sJCCXvLTA/zh-cn_image_0000002762846835.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=44C1C9A21A7F5E5BA24E04C763B95962925A1893B1E3D2CA673E7CF293AAD51C)

给文本组件绑定上字符串变量description。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/8rIgCNwLQ2mSTpo7Klk4kg/zh-cn_image_0000002763006721.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A5340EBBD3F4913693D5E434E77F77BAB14E781C3D530DDB24807F63E971781)

对选项组进行变化时事件配置，执行动作选择设置变量值，变量选为文本标签绑定的变量description，变量值选择组件变量DualSelect-0。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/rlCnZOBnRweoBterWb8MAg/zh-cn_image_0000002733447194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B6E2A172CFD6F68C107C44C24280BC2ABE8F9141BCFABC459C56B58577EEE67)

如果此时是多选模式，两个选项都被选中，默认文本就会变成是两个选项值以“，”拼接的情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/6AO7w9iSQZGUa4TUxNBeXg/zh-cn_image_0000002733287318.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA570879BE9B8B92AF04F0FCDC9F6D9F78E78C6F8C64E990A64568A969283C02)
