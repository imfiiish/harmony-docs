---
title: "为HarmonyOS 5.0及以上游戏创建加桌卡片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-interact-card-dev-app-0000002317894956
fileName: games-quickgame-interact-card-dev-app-0000002317894956
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 创新体验 > 创新互动卡片 > 开发指导"
updated: "2026-10-26 08:59:30"
---
# 为HarmonyOS 5.0及以上游戏创建加桌卡片

在DevEco Studio中为您已有的HarmonyOS 5.0及以上游戏创建加桌卡片。

#### 工作准备

前往[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-studio)下载并安装6.0.0 Release及以上版本的DevEco Studio。

#### 开发步骤

1. 在DevEco Studio中打开HarmonyOS 5.0及以上游戏，右键选择“New > Service Widget > Dynamic Widget”，创建卡片页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/8cbyY4CvThS3dR9gHBr89g/zh-cn_image_0000002366336094.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=34485840AE91ECC5A2CD9DFCB43AFB7D8A61AE08DDA65A93B9A5C9718D3E2E8A)
2. 在弹出的窗口中填写卡片页面信息，其中“Support dimension”必须选择“4*4”，完成后点击“Finish”，生成卡片页面的配置文件form_config.json。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/KxJnIsTwQtiJyHeEfy2uGw/zh-cn_image_0000002399815909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC20F63844BEF2E87324C070E9AEFF92E1AA26B6C505F100B247AB9C841F3C7B)
3. 在form_config.json文件中配置如下参数：
  | 参数 | **类型** | **必填**(M)/选填(O) | **说明** |
  | --- | --- | --- | --- |
  | targetBundleName | string | M | 创新互动卡片的包名。与HarmonyOS 开发者中心创建快游戏时填写的应用名称保持一致。 |
  | subBundleName | string | O | 互动卡片的独立分包名。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/KrvYwcD-RLSDCHXVY6_-6g/zh-cn_image_0000002366176230.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=577A4DDC8B848303E42B9A2CED4F69B11328CBC0CA06F8E171EEE74FEDDE817D)
