---
title: "测试验证收益"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgp-dynamic-render-test-0000002624457130
fileName: pgp-dynamic-render-test-0000002624457130
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏管线（PGP） > 动态渲染SDK"
updated: "2026-10-26 08:58:58"
---
# 测试验证收益

动态渲染SDK通过获取和汇总系统和游戏状态信息，识别玩家所处的环境和游戏场景，例如玩家挂机场景（如静置挂机、运动挂机）、环境光昏暗场景、系统组件（如虚拟键盘）覆盖游戏画面、物体（如手掌）覆盖游戏画面等场景。

SDK返回针对这些场景的分辨率、帧率和屏幕亮度建议，由游戏引擎根据建议调整渲染分辨率、渲染帧率和屏幕亮度，以降低游戏发热，提升玩家手机续航。

#### 测试游戏

- 测试优化后游戏场景的功耗、性能。
- 测试游戏整体的稳定性、安全性、兼容性。

#### 验证优化收益

验证整个游戏优化收益的步骤如下：

1. 获取底电流。请把游戏优化场景截图当手机桌面壁纸，关闭手机所有的后台任务，调整屏幕亮度至最高并保持亮屏，由此测出无游戏运行时的系统底电流。
  因系统功耗影响因素较多，尤其是显示功耗影响较大，因此在收益测试过程中可以选择排除干扰。
2. 使用开源性能工具，例如游戏性能诊断（HiSmartPerf），分别抓取整个游戏优化前、后的数据指标。请保持相同配置项、使用相同场景进行优化前、后的对比测试，抓取并填写游戏优化效果验收报告中的数据指标。您可以优先选取性能和功耗相关指标作为主要测试指标，CPU、GPU、DDR相关指标作为参考数值。
3. 验收报告将会自动计算优化后的效果和收益。优化差异/效果计算公式如下：
  | 优化数据 | 计算公式 |  |
  | --- | --- | --- |
  | 优化差异绝对值 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/XEScd-UjRleY8XaAOlscgw/zh-cn_formulaimage_0000002678415895.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=60FBB92919F3D9612749C61F2A8AE41A9456B1AE8E8D693A1E1421F78835FFE4) |  |
  | 优化效果 | 帧率 | - |
  | 功率/电流 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/x6bwhiy0Qe--9D41GrrsbQ/zh-cn_formulaimage_0000002648176294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FAA0CBFE72BBBCC12377AECF2839F6F0B87F33EFA64241E391B070244D067E4) |  |
  | 单帧功率 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/V5O_uxCeRpexlTCjaxZ4eg/zh-cn_formulaimage_0000002678415897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F4C04BA8BF645610F563CAFE0C6F8B96B6AD6DC2E99A9906C64B9CCF24360E2) |  |
  | CPU、GPU、DDR核心参数 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/dsGAWG4RQRyLpDnXxmjNsA/zh-cn_formulaimage_0000002648176296.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=104DE59DA7CC62702B41780CD98B70E909E12E5B5D92BEF431F8DEC2CB87D10A) |  |
