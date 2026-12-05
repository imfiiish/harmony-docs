---
title: "任务可视化与执行"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-task-visualization
fileName: ide-task-visualization
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 构建应用"
updated: "2026-11-28 01:32:31"
---
# 任务可视化与执行

从DevEco Studio 6.1.0 Beta1版本开始，Hvigor提供任务可视化窗口，用于展示工程和各个模块常用的构建任务，便于快速执行。

1. 点击编辑窗口右侧工具栏的Hvigor，或者菜单栏View > Tool Windows > Hvigor，打开任务可视化窗口，会显示当前product和构建模式下的任务，切换product和构建模式时会同步工程，同步成功后会刷新任务列表。
  - Tasks：工程级的任务。
  - Run Configurations：Run/Debug Configurations窗口中的任务。
  - 其他目录：模块级的任务，如entry。
  其中工程级和模块级的任务，build和help目录下是Hvigor的默认任务，other目录下是开发者[自定义的任务](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-task)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/nyhZ6KUWTdyj5gwT4AzjVw/zh-cn_image_0000002821743253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=26D2AD7689A74798F3FB653091FE80852A2C5AC8DA98885AFD575189E5B60864)
2. 可以通过鼠标双击、鼠标右键或Enter键快速执行一个选中的任务，也可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/UUT2s5AiRJKFUJ443wn9KQ/zh-cn_image_0000002793023310.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=66A00B8F541B62F2EB6A5E974D807D6790FFF8009DEAA6AA32AE2E9AA8E03FF9)打开Run Anything窗口，搜索任务并双击执行。
