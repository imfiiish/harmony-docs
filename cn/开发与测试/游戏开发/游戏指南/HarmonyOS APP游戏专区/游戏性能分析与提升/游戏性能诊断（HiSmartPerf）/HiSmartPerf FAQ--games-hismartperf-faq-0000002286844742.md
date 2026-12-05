---
title: "HiSmartPerf FAQ"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-faq-0000002286844742
fileName: games-hismartperf-faq-0000002286844742
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 游戏性能诊断（HiSmartPerf）"
updated: "2026-11-12 01:26:16"
---
# HiSmartPerf FAQ

#### 如何解决一直显示“正在连接采集器”

手机连接HiSmartPerf-Editor工具后，界面一直显示“正在连接采集器”，这是因为工具的安装路径可能有中文。您需要卸载工具重新安装，且保证安装路径中没有**中文**和**空格**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/4IhEwhAoRy-c3u9sbdfKxA/zh-cn_image_0000002780839132.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=45A37C459D603A653E4D83F0F2F352456E96012DB550886BC38BC71EC170D42D)

#### 手机设备如何成功连接电脑

1. 打开手机的“设置”应用，进入“关于手机”页面。
2. 快速、连续、多次点击“软件版本”，直到提示“您正处于开发者模式！”或“您已处于开发者模式，无需进行此操作”，表示您已进入当前手机设备的开发者模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/akOoQUZaTlGBzc1QRErmtg/zh-cn_image_0000002786618830.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=742501A8FBA99AE9D408F1CCEADDD07587370AE5DCE18387B95601CA7A06466A)
3. 在“开发人员选项”页面打开“USB调试”、“仅充电模式下允许ADB调试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/CK09sY8AT6ycT78kN4Mqqg/zh-cn_image_0000002786458894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB7CAB38C066F1AD5F30AA395BE9E36A69F2A4CFD2AB25EF14C0E14725EA1E45)
4. 在底部弹出的“是否允许USB调试？”窗口上点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/oZk6RUAYReigrj3A_caWww/zh-cn_image_0000002382174921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=04162FACBD2B56B1F80D24E67D192E5640BFD2D114517D79B96F5E62E313E3D4)
5. 使用USB数据线连接手机与电脑，并在弹出的“USB连接方式”窗口上选择“仅充电”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/jD-_7D0sTbyAtE90jQ8l2w/zh-cn_image_0000002382055217.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BC9DF2CC768C7C9313399C87A269759B75D02AF2665EC25D7B823CEA39B0850)
6. 继续在“是否允许USB调试？”窗口上点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/_Yv6uiuBRpWPFgFftBTGnw/zh-cn_image_0000002382174917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4C66CF04096550CBAEFF74EBFB03C5AC82384D6A0C875F84EC5958B509D9CB3)

#### 如何解决无法读取RS树

使用Editor时建议使用设备自带的HDC工具。
