---
title: "报表分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-view-report-0000002351933753
fileName: games-quickgame-view-report-0000002351933753
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 运营快游戏"
updated: "2026-10-26 08:58:21"
---
# 报表分析

#### 快游戏用户报表

1. 登录HarmonyOS 开发者中心，进入应用管理页面，在左上角筛选需要查询的快游戏。
2. 选择“分析 > 分发分析 > 快游戏用户报表”。
3. 选择国家/地区、操作系统、起始时间和结束时间，查询相关数据。
  - 操作系统可选择“HarmonyOS NEXT”和“EMUI & HarmonyOS”。
  - 起始时间和结束时间的时间跨度不能超过31天。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/Jc2mrzNwSMipfOydCSRXNw/zh-cn_image_0000002366174914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=D389A55BC2FC4DB51AC7C6423A0B5F054EACFDA22172870790C7EDC949C3452A)
4. 如需将报表数据保存到本地，可点击“下载表格”，将统计数据以Excel形式下载。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/VgmGVTX1R9qm_Ln3ga3CYw/zh-cn_image_0000002399694721.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2B0ED32098A6C9E321B24AEA3CC3D2FEB4D6A85E4C5C5188CC2FF815BDD4825)
  统计项说明如下表所示。
  | 统计项 | 说明 |
  | --- | --- |
  | 用户总数 | 历史曾经打开过快游戏的用户去重总数（账号数，数据从22年1月开始累计）。 |
  | 当日新增用户数 | 当日新增的用户去重数（账号数）。 |
  | 日活用户数 | 当日打开过的用户去重数（账号数）。 |
  | 日活率 | 日活用户数/用户总数（账号数）。 |
  | 当日桌面图标打开用户数 | 当日通过桌面图标打开的用户总数（账号数）。 |
  | 次日留存用户数 | 当日首次打开的用户中后一日再次打开的用户数量（账号数）。 |
  | 次日留存率 | T+1日（明日）留存用户数/T日（今日）打开用户数。 |
  | 7日留存用户数 | 当日首次打开的用户中，T+6日再次打开的用户数（账号数）。 |
  | 7日留存率 | T+6日留存用户数/T日（当日）打开用户数。 |
  | 月活用户数 | 最近31日（含当天）打开过的用户数（账号数）。 |
  | 月活率 | 月活用户数/用户总数（账号数）。 |

#### 快游戏运行报表

1. 登录HarmonyOS 开发者中心，进入应用管理页面，在左上角筛选需要查询的快游戏。
2. 选择“分析 > 分发分析 > 快游戏运行报表”。
3. 选择国家/地区、操作系统、起始时间和结束时间，查询相关数据。
  - 操作系统可选择“HarmonyOS NEXT”和“EMUI & HarmonyOS”。
  - 起始时间和结束时间的时间跨度不能超过31天。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/DgJ1WIsVS4CLZBIlfSl0JA/zh-cn_image_0000002366334798.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C17D46EBF094E6A0C39BE57ABBBEE67F979609748800254D2CC7D913221619F)
4. 如需将报表数据保存到本地，可点击“下载表格”，将统计数据以Excel形式下载。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/aQ0ANbb5SweKlJsoY6fvsw/zh-cn_image_0000002399814609.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=D357198DD9DA4EB7B783CE7DA13790CEEFBF02ADAD8D4FDE7D170A1AFAC4CF64)
  统计项说明如下表所示。
  | 统计项 | 说明 |
  | --- | --- |
  | 打开总次数 | 用户累计打开总次数，数据从22年1月开始累计。 |
  | 当日打开次数 | 用户当日打开总次数。 |
  | 当日使用时长（秒） | 当日所有用户累计使用时长（秒）。 |
  | 当日人均使用时长（秒/用户） | 当日使用时长（秒）/日活用户数（账号数）。 |
  | 当日桌面图标打开次数 | 当日通过桌面图标打开的总次数。 |
  | 当日净增桌面图标数 | 当日净增桌面图标数（当日成功-当日删除）。 |
  | 添加桌面图标数 | 当日添加桌面图标总次数（含操作成功和失败次数）。 |
  | 添加桌面图标数（成功） | 当日成功添加桌面图标数。 |
  | 删除桌面图标数 | 当日删除桌面图标数。 |
  | 当日净增用户收藏数 | 用户当日添加到收藏的总数（当日添加-当日取消）。 |
