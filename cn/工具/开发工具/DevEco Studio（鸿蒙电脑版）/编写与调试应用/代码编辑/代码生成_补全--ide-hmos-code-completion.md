---
title: "代码生成/补全"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-completion
fileName: ide-hmos-code-completion
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑"
updated: "2026-11-28 01:35:38"
---
# 代码生成/补全

#### 代码自动补全

提供代码的自动补全能力，编辑器工具会分析上下文，并根据输入的内容，提示可补全的类、方法、字段和关键字的名称等，支持模糊匹配。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/okB3aEiQSju6l5y2Od7ZVg/zh-cn_image_0000002791841074.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C9DC07CE2253A5C9705AEB3CC5F29A0F0298AECC8BD0C7D925BA5E2E70917FF)

#### 快速生成get/set方法

编辑器支持为类成员变量快速生成get和set方法。

将光标放置在当前类中，单击右键选择**生成...****>** **Getter and Setter**，完成方法的快速生成。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/puAXaaO6RZq8KD6pKo_ZPQ/zh-cn_image_0000002820681011.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B30BD2605BB2D42F535A8BD4DC685D81973BC3317FE9B103F3C6EE45294E77E)

#### 代码后缀补全

进入**设置> 扩展> 代码补全**界面，勾选开启代码后缀补全功能。

编辑器支持代码后缀补全功能，在语句末尾输入'**.**'和特定的后缀字符进行联想补全。

当前后缀补全支持arg、await、else、fori、forin、forof、forr、if、instanceof、itin、log、not、notnull、null、par、return、switch、throw、try、typeof、typeofif、undef的联想。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/ru20qF0ATHGnvqI5ZaUhAg/zh-cn_image_0000002820721015.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF547C71F77560318CDA0D0FBF293F3C45046A63C3EC19DB39AEE47FDD8BF174)

例如在ArkTS代码的语句末尾输入.try并选择**try补全项**，可将语句自动添加到try代码块中，并生成catch代码块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/oYZjroXSRo2PyrmJvDv21Q/zh-cn_image_0000002792001050.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A11BB77AC29FEEE3FA28F1FBC1563852F7FF7FB4E5602716434E4F2144448E6)

#### 生成版权

编辑器支持为.ets文件快速添加版权信息。在文件任意位置单击右键并选择**生成...**，在弹窗中选择**版权**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/z2qDdCw6QAWtqUJl7fvelQ/zh-cn_image_0000002792001048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=657CBB6EDEE711C170B98AC6C57E1FA0173A8C4F73A8A98A44A0738C00DCEA39)

若未配置版权模板信息，请按照提示信息，在设置下的**编辑器 > 版权**面板中，勾选**版权文本**并填写版权信息，返回文件鼠标右键选择**生成 > 版权**，则会在当前文件上方生成版权信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/2CdQICnuTzWVO8ZV4FsQ4A/zh-cn_image_0000002820681009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=E822A52BEC7B1A000FFB42F0EA17714B519AE6CD808343F414126165F82C946A)
