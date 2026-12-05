---
title: "生成睫毛图"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-icon-generation-0000002624643579
fileName: games-quickgame-tool-icon-generation-0000002624643579
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏开发者工具"
updated: "2026-10-26 08:58:39"
---
# 生成睫毛图

快游戏开发者工具支持睫毛图工具，帮助您生成统一的小游戏图标样式。

1. 在快游戏开发者工具中打开需要生成小游戏图标的项目，点击“工具 > 睫毛图工具”，进入生成睫毛图页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/v8fg0YFLRv62sq6eEuuAgQ/zh-cn_image_0000002624524071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B9B15DAC2D4781F81BB0B89B26E11AA9BD021323689E2E815FA96892FAB559E)
2. 点击“选择图片”，选择用于制作睫毛图的本地图片。图片尺寸及要求如下：
  | 参数 | 要求 |
  | --- | --- |
  | 图片格式 | 格式为PNG、JPEG或JPG的静态图片资源。 |
  | 图片尺寸 | 大小为1024px*1024px的正方形图片。 |
  | 图片背景 | 不透明。 |
  | 质量要求 | 图标内容需清晰可辨，避免存在模糊、锯齿、拉伸等问题。详情请参见[元服务图标设计规范](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-overview-0000001900384976#section158386422413)。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/zvhNuxJaTnmZXItdG769lw/zh-cn_image_0000002594244456.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=136DD767B54C5E90CE86CEA14A21D66EC1EC7396CF5AC1914ADBE60D42454F41)
3. 图片导入后可以选择图片外圈颜色。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/Wb4rTmreQ4SAg_KZayFiwA/zh-cn_image_0000002624643913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=A89F27B2C9A1ED715361CA91B0F7334674420E5438E13300A9E31DC3444A477D)
4. 下载生成的睫毛图，并保存至您选择的位置。
  - 点击“下载元服务图标(512 * 512 px)”，此时保存的图标尺寸为512px*512px。可在小游戏module.json5文件的icon字段中配置该图标作为小游戏图标。
  - 点击“下载元服务AppGallery Connect上架图片（216 * 216 px）”，此时保存的图标尺寸为216px*216px。后续在HarmonyOS 开发者中心上架小游戏时，需使用该图标作为应用图标上传。
