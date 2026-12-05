---
title: "构建发布工程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-creator-release-0000002290527377
fileName: games-creator-release-0000002290527377
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏的系统适配 > Cocos Creator引擎游戏的系统适配"
updated: "2026-10-26 08:58:34"
---
# 构建发布工程

完成游戏适配后，需从Cocos Creator引擎中构建发布工程。此处以Cocos Creator 2.4.15引擎为例。

1. 在Cocos Creator 2.4.15顶部菜单选择“项目 > 构建发布”，在弹出的“构建发布”窗口填写配置项后，其中：
  - “发布平台”请选择“HarmonyOS Next”。
  - “应用名称ID”请填写游戏包名。获取方式请参见获取游戏包名。
  - “js引擎”请选择“JSVM”。
  完成后点击“构建”，构建发布工程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/lajBguzESGyRr0GdM0LYXQ/zh-cn_image_0000002382174613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121332Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD916D9A7E8D5AF49F1B28A63953E0F4768872812E129919F5DF841FB925A5CD)
  - Cocos Creator 2.X工程相对游戏项目路径为build\jsb-link\frameworks\runtime-src\proj.harmonyos-next。
  - Cocos Creator 3.X工程相对游戏项目路径为native\engine\harmonyos-next。
2. 在DevEco Studio中打开工程，工程目录结构说明如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/EpSCDmmgQXylC8MTvnhRQg/zh-cn_image_0000002652915208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121332Z&HW-CC-Expire=31536000000&HW-CC-Sign=C860EEFF0E4ACC6CBFEA0CD3627D799C43EF7AF580E266F39D57BDBC9A40ABDE)
