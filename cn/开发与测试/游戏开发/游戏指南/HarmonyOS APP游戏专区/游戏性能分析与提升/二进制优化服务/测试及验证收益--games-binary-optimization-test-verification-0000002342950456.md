---
title: "测试及验证收益"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-test-verification-0000002342950456
fileName: games-binary-optimization-test-verification-0000002342950456
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 二进制优化服务"
updated: "2026-10-26 08:58:40"
---
# 测试及验证收益

二进制优化主要优化SoC系统级芯片、DDR，优化后的效果体现在游戏过程中手机性能、功耗。游戏完成二进制优化后，您可以测试游戏、验证优化收益。

#### 测试游戏

- 测试优化后游戏场景的功耗、性能。
- 测试游戏整体的稳定性、安全性、兼容性。

#### 验证优化收益

验证整个游戏优化收益的步骤如下：

1. 获取底电流。请把游戏优化场景截图当手机桌面壁纸，关闭手机所有的后台任务，调整屏幕亮度至最高并保持亮屏，由此测出无游戏运行时的系统底电流。
  因系统功耗影响因素较多，尤其是显示功耗影响较大，因此在收益测试过程中可以选择排除干扰。
2. 使用开源性能工具，例如HiSmartPerf-Editor，分别抓取整个游戏优化前、后的数据指标。请保持相同配置项、使用相同场景进行优化前、后的对比测试，抓取并填写游戏优化效果验收报告中的数据指标。您可以优先选取性能和功耗相关指标作为主要测试指标，CPU、GPU、DDR相关指标作为参考数值。
3. 验收报告将会自动计算优化后的效果和收益。优化差异/效果计算公式如下：
  | 优化数据 | 计算公式 |  |
  | --- | --- | --- |
  | 优化差异绝对值 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/8YlAm_ryRhulo_zXKXy_jw/zh-cn_formulaimage_0000001587508949.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3BDF839A27D6C5CC5704EB3AA5AC8357F04B9D0AF054838DB5EC507234EE264) |  |
  | 优化效果 | 帧率 | - |
  | 功率/电流 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/IC8-or4EQzCh22VIaKEDjA/zh-cn_formulaimage_0000001530025754.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=2951CE24C815C9D3E3A48945EB7326FBF88D33CCEB3E516E0E211C90BEFE9837) |  |
  | 单帧功率 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/14hc1YttR06-MdJK9zDdRA/zh-cn_formulaimage_0000001530349222.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=3847E25B454E82076506BE092FDD7592DC2CBCD808C2D6BFEF778AEEC6FF3206) |  |
  | CPU、GPU、DDR核心参数 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/lmZsebICSyiowUxMyISILw/zh-cn_formulaimage_0000001580070141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0DF0907E4B2A9A078D7A09FE3B48FE18176E763777C376EBA363872FF8545D4) |  |
