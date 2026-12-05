---
title: "单用户查询"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gpm-single-user-query-0000002332911097
fileName: games-gpm-single-user-query-0000002332911097
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 游戏性能管理（GPM） > 在HarmonyOS 开发者中心查看数据"
updated: "2026-10-26 08:58:50"
---
# 单用户查询

您可在此处查看用户维度的性能数据，支持设置时间跨度，具体用户ID，指标范围及机型、版本等条件筛选过滤数据。同时每条数据提供详情页展示详细性能数据。

客户端采集上报数据后3小时左右可在该页面查看性能数据。

#### 查询单用户数据

1. 登录HarmonyOS 开发者中心， 选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/DGJ32zEJSy-EM8piuT-njQ/zh-cn_image_0000002751445280.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F77896125753FC69C48EC45FAB1EB27C7F2BF87146A498453093B1FC9CD99F5)，在筛选列表选择需要查询单用户数据的游戏。
2. 点击“质量和运维 > 游戏性能调优 > 游戏性能管理 > 单用户查询”，按条件查询数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/CHFa3foYRjee31mnbb6z2w/zh-cn_image_0000002781004195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=A22D2430825AB5FD46EA3B25D1D531623BDE674C0D5438EBB7E1F3DA9BA5405D)

#### 查看详情

在单用户查询列表点击“操作”列“查看详情”，可进入详情页查看该条记录更详细性能统计数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/X2e4rqwMTcykNHUKRhOpJQ/zh-cn_image_0000002792080571.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0212A63253C7E37FA7D39B13D7D0A30CC7533B5D0984C5275EF53F4A6D202E4)

详情页包括对局性能总览，基础信息，FPS数据，CPU数据，内存数据，功耗数据六个模块。各模块页面展示及指标说明见下文。

鼠标悬停折线图上任一点，您可查看该坐标点各指标的具体数值。

#### 对局性能总览

当前对局数据速览，详细数据可在下面每个模块中查看。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/THt-oerWTDKdJ8AGy3Ea6w/zh-cn_image_0000002052332661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=69A2BF919890C30B296972035ECE30D2D0CD3AC26244DCCAEA60DEB217E12F4D)

| 数据项 | 说明 |
| --- | --- |
| FPS均值（帧/秒） | 总帧数除以总时间（秒）。每秒帧数FPS（frame per second）= 1000ms/帧生成时间（毫秒）。 |
| 帧时间>100ms帧数（帧/小时、百分比） | 帧/小时：平均每小时帧时间>100ms的次数；百分比：帧时间>100ms帧数/总帧数×100%。 |
| PSS内存峰值(MB) | Android/HarmonyOS PSS内存每用户峰值的平均值。 |
| 对局耗电量（mAh） | 每10分钟耗电量（mAh）=平均电流 *（600/3600）。 |

#### 基础信息

本次对局数据的基本信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/Fx6uMA0QSRyAnH-CveaPPA/zh-cn_image_0000002095771609.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=37C96E80139D86C994D2774814C1FE55F1EE720BFF08B471ED8C92A6A91F708D)

#### FPS数据

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/gyxCl1fZSH6jgpQrncua8Q/zh-cn_image_0000002515796239.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE614E381835ACD2396D78DCAC0CC265681DB03454540D4A745A0F5AB1F6084B)

- “屏幕展示状态”为“全屏无小窗无下拉框”时不展示阴影。
- “通话状态”为“通话”时展示阴影。

| 数据项 | 说明 |
| --- | --- |
| FPS峰值（帧/秒） | 采集时间内帧数的峰值。 |
| FPS均值（帧/秒） | 总帧数除以总时间（秒）。每秒帧数FPS（frame per second）= 1000ms/帧生成时间（毫秒）。 |
| FPS抖动（次/小时） | 抖动次数总计×3600/总时间（秒）。默认当相邻两点的FPS差值大于等于8，记为一次抖动。 |
| FPS卡顿（次/小时） | 卡顿次数总计×3600/总时间（秒）。默认当相邻两帧之间的帧时间差大于100毫秒，记为一次卡顿。 |
| FPS低帧（次/小时） | 低帧数总计×3600/总时间（秒）。默认当FPS低于18帧时，判定为低帧。 |
| 最低帧率（帧/秒） | 采集时间内帧数最低值。 |
| Jank卡顿（次/10分钟） | 平均每10分钟的Jank卡顿次数。同时满足以下两条件，则认为是一次Jank卡顿： 帧时间>前三帧平均耗时2倍。帧时间>两帧电影帧耗时 (1000ms/24*2≈83.33毫秒)。 |
| BigJank卡顿（次/10分钟） | 平均每10分钟的BigJank卡顿次数。同时满足以下两条件，则认为是一次严重卡顿BigJank： 帧时间 >前三帧平均耗时2倍。帧时间 >三帧电影帧耗时(1000ms/24*3=125毫秒)。 |
| 帧时间>100ms帧数（帧/小时、百分比） | 帧/小时：平均每小时帧时间>100ms的次数；百分比：帧时间>100ms帧数/总帧数×100%。 |
| Stutter卡顿率（%） | Jank卡顿时长/总时长。 |

#### CPU数据

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/YA9UBryMTSGZrOABOoPnFw/zh-cn_image_0000002037461141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=C12F7B06B31ABA76AB8DECE80340D9CE9892340FA46B45DCB763CA8EC67AA684)

#### 内存数据

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/GAKN4AVvTyOXuhfMbFR_aw/zh-cn_image_0000002037461829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA92780DBA917B0C678C5EAF82F969C8CA4DBCEB6E9F7CE159917EFD1856BA57)

| 数据项 | 说明 |
| --- | --- |
| PSS内存峰值（MB） | Android/HarmonyOS PSS内存占用数据的峰值。 |
| PSS内存均值（MB） | Android/HarmonyOS PSS内存占用数据的平均值。 |
| VSS内存峰值（MB） | Android/HarmonyOS VSS内存占用数据的峰值。 |
| VSS内存均值（MB） | Android/HarmonyOS VSS内存占用数据的平均值。 |
| 整体内存峰值（MB） | 整体内存占用峰值。 |
| 整体内存均值（MB） | 整体内存占用平均值。 |

#### 功耗数据

包括功耗、电池状态和温度数据。

充电时电流、功耗不会采集计算。

- 功耗
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/wp6IguzYS_OF52Xy-1fLQQ/zh-cn_image_0000002113955817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=050478938DD7ECFE907479BB972CFB4536CC00C23B5C91C1CD4855ED70E2AAA2)
  | 数据项 | 说明 |
  | --- | --- |
  | 电流峰值（mA） | 所有电流上报点的峰值。 |
  | 电流均值（mA） | 所有电流上报点的算术平均值。 |
  | 功耗峰值（mW） | 所有功耗上报点的峰值。 |
  | 功耗均值（mW） | 所有功耗上报点的算术平均值。 |
  | 对局耗电量（mAh） | 每10分钟耗电量（mAh）=平均电流 *（600/3600）。 |

- 电池状态
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/6KtyaeURTCWJpwOsc8cxOQ/zh-cn_image_0000002113882097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=03888B959DC34B5FB5DC8A978617B07FEBBE7BC02B10A7B7A59B26DF26DA6C6C)
- 温度
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/pJyVoLgtRdefYX-fa7P7LA/zh-cn_image_0000002113957821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=15F08D64230D379B9B41E7F47277F3971D04685393405804FF0E6A02E19B7651)
  | 数据项 | 说明 |
  | --- | --- |
  | 电池温度峰值（℃） | 所有采样点电池温度的峰值。 |
  | 电池温度均值（℃） | 所有采样点电池温度的平均值。 |
  | 温控 >= Level 4比例（%） 说明： 仅限HarmonyOS 5.0及以上平台采集该指标数据。 | 手机温控档位达到4档及以上的用户数/总的用户数 *100%。 |
