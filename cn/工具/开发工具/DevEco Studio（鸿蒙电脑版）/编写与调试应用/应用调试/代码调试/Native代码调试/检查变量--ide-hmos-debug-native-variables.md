---
title: "检查变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-variables
fileName: ide-hmos-debug-native-variables
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:36:15"
---
# 检查变量

调试时，在“变量”页面查看变量，支持查看全局/静态变量、寄存器变量和局部变量。

#### 查看全局/静态变量

点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/aU5bFOMSQjCFTvroqtUbTQ/zh-cn_image_0000002820680871.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=348C0EA1E2D8FA5DCA46A44175B60AE23F0AB6E2D8AA7A1ECA5E85E79058383A)按钮，在菜单中点击**Application**并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/70mpDZhiSx2OHnTHUKgK9A/zh-cn_image_0000002791840940.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0991B9EC29128334391B246262BFB098798BB871577A46960C7308B5681DDAD)按钮打开配置界面。在**调试器**中勾选**在变量面板中显示静态/全局变量**，调试过程中变量列表会展示静态/全局变量。

#### 变量监视/表达式求值

通过在变量页面的输入框输入需要监控的变量或变量表达式，在每次程序停住之后会计算表达式的值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/4Hpz4DVoRBGKbb5r5TyV-Q/zh-cn_image_0000002820680877.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2E11F2B19A8F88BE05982EA279C0A25F0FA6ABBAA41AFEDC1F65D9831E09756)

#### 查看函数返回值

当使用“Step Out”从一个函数内步出后，变量列表中的“ReturnValues”会展示所步出函数的返回值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/1_9LkFCfT7Gf58qnVqF4uA/zh-cn_image_0000002792000912.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0126D64ECF6651B760E8B0EFEC2A18BF025D14B648741BD9EB5F98E933EB565D)

- 不支持查看长度超过64位的数据结构；
- 不支持查看引用类型返回值。
