---
title: "设置配置项"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-authorization-free-0000002351893449
fileName: games-quickgame-authorization-free-0000002351893449
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > HarmonyOS 开发者中心准备"
updated: "2026-10-26 08:58:23"
---
# 设置配置项

#### 配置免授权登录

打开快游戏需授权用户头像和昵称，但授权过程影响游戏的加载速度及玩家的使用体验，您可以为快游戏配置免授权登录，减少快游戏的授权频率，提升玩家的用户体验。

1. 登录HarmonyOS 开发者中心，进入应用管理页面，在左上角筛选需要查询信息的快游戏。
2. 选择“开放能力配置 > 游戏服务”，在页面右侧配置“即点即玩游戏不使用用户头像和昵称”，即在“花瓣轻游”和“花瓣轻游”客户端打开快游戏是否免授权登录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/tzGgSQmcQhGasU6vocQX_g/zh-cn_image_0000002366003788.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB5A019FC12C62280AF45BFBDD0935F54D98B0680D03CC79FD1280AE06644DA3)
  - 打开“即点即玩游戏不使用用户头像和昵称”将免授权登录快游戏。首次打开免授权登录的快游戏会有如下提示，后续玩家再打开快游戏将直接进入游戏界面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/9UhIKkYrS1ClisHUnvFZQw/zh-cn_image_0000002399803485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AF104F77775D3C477B9C89194816359E2915D29660A8142E59F10D0D02F7015)
  - 关闭“即点即玩游戏不使用用户头像和昵称”，玩家打开快游戏时均出现如下授权登录页面。
    在非必要情况下，建议不要关闭此开关。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/PklUpxWhR32B1xEkvG64LQ/zh-cn_image_0000002366163692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD6E20D50CC71D73C54E559F2C8BA51EB72EE1246FAE513E7907F4FCF56B72C6)
