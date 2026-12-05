---
title: "智能步入"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-smart-step-into
fileName: ide-debug-arkts-smart-step-into
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:26"
---
# 智能步入

当代码行存在多个函数嵌套或调用时，开发者可以通过Smart Step Into的能力来步入到想要调试的函数内，如果在调试时想跳过某些文件，也可以自定义需要跳过的文件列表。

#### 智能步入

1. 启动调试，如果断点所在的一行内存在多个方法调用，可以通过点击调试窗口的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/XozOMegbRsWNtFLyhs5IvA/zh-cn_image_0000002793023848.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B44223E38B8D48CFE225A0B73B1556F439577FDE27571CED83B5C01208C3EB71)按钮或快捷键Shift + F7高亮展示可步入的函数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/4jlXinUMS2y8Iu97dlAIwA/zh-cn_image_0000002793023850.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=77E8CB2329EFF80E48292BB725E968B30715C10AC30F213E68DF3A2FD1C2B9AE)
2. 点击其中一个函数即可步入。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/F0CDC08LS4a1SBg2OdoHsA/zh-cn_image_0000002821743789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=59470BE5D27B7C95C457D85AA407D731899AF9BAF668EA022298DF59905E703A)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/P3DCcm5HSdGV8WoMJmWUkA/zh-cn_image_0000002792863890.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D93D6194A8350F8C1F546555878D8F9B85E0BE2214C592BF97AF2B5F270D7B9)

#### 过滤脚本文件

1. 点击**File > Settings**（macOS为**DevEco Studio > Preferences/Settings**）**>****Build, Execution, Deployment > Debugger > Stepping**，勾选**Do not step into ArkTS scripts**， 可在调试时禁止智能步入某些脚本。使用工具栏按钮管理要跳过的脚本列表。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/xXb5zq1SRpSutaZAIVnzqQ/zh-cn_image_0000002821823797.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9624A7B23B1471EF8C4FC77171E1FC177F1DC49BAF88846E3BEE253F950AB121)
2. 单击 **+**按钮可添加新的脚本过滤器。在打开的对话框中，输入要跳过的文件名称或使用通配符。例如，如果要始终跳过 JavaScript文件，请输入 *.js。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/augBH4sfRU6hOe47jWd2ig/zh-cn_image_0000002821823801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B398C48D814B773BDB602AA0C1EE823C0CCA3E4E292CA376876E14943714C54)
