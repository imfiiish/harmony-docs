---
title: "分析应用销售和订阅情况"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-anaiyze-app-order-0000002675419033
fileName: agc-help-anaiyze-app-order-0000002675419033
lang: cn
section: "上架分发与运营 > 运营 > 应用报表分析 > 应用报表分析"
updated: "2026-10-09 13:46:38"
---
# 分析应用销售和订阅情况

#### 数字商品服务分析

1、您可以在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)首页，点击“应用管理”。选择您的应用，点击“运营分析 > 数字商品服务分析”。

“数字商品服务分析”报表包含“[概览](#section730412118014)”、“[销售-产品销量](#section1492154014111)”、[销售-销售额](#section166761019104714)”、“[订阅摘要](#section10971768480)”、“[订阅-持续使用情况](#section9933185012537)、”“[订阅-状态](#section566019242563)”和“[订阅-事件](#section1907144716217)”七个页面，便于您查看销售和订阅情况。

数字商品服务分析仅支持查看2024年9月23号以后的数据。

2、您也可以通过[应用推广引擎-数据分析-商业经营](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/digital-product-data-0000002535724528)查看数字商品销售指标。

#### 概览

展开“数字商品服务分析”，进入“概览”页面，可以查看到应用以及应用内数字商品的销售情况概览。

页面显示衡量数字商品销售表现的5个数据指标：“App销量”、“数字商品销量”、“销售额”、“每付费用户平均销售额”、“每笔交易平均价值”。

- 数据指标说明

| 指标名称 | 指标说明 |
| --- | --- |
| App销量 | 包含免费App和付费App的下载数。通过“更新下载”带来的App下载数不包括在内。 |
| 数字商品销量 | 包含消耗型、非消耗型和自动续费订阅3种数字商品的总销量。退款数量已从总数中减去。 |
| 销售额 | 向购买数字商品的用户收取的总金额，退款金额已从总数中减去。请注意，销售额不等于您的收入。 |
| 每付费用户平均销售额 | 由销售额除以付费用户数，退款金额未包括在内。 |
| 每笔交易平均价值 | 付费金额除以付费次数。 |

- 每个指标右侧都默认展示了变化百分比，即所选周期和上一周期的环比变化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/rDF8AItWS6unfe18tprbGw/zh-cn_image_0000002376891216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=92D0FF4740DE1B56C581747E47009499D75C493F32CE83AADF6783D6BC8D06F6)

- 点击变化值，将会切换为绝对值进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/hQ6fjxdDQYCNdt1JTPQcIA/zh-cn_image_0000002410570713.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=2194F785748D7209CE044B3829A3F99C3DD26F183D050F1D4856F3FF67ABE71D)

- 每个指标下的柱状图，鼠标悬停，可以查看到近30天的每日指标值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/QdqX-rxuShepApafFfjxYQ/zh-cn_image_0000002376892060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E865BDFCC716816B052CC95D9FE0C161320E678A04B3F8DF2DDC263F5933A5C)

- 点击页面左上角“添加分析维度”，可以筛选在不同的地区、不同类型设备上的销售表现。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/JiUo-tT0T7WSES0TKYUieA/zh-cn_image_0000002733529000.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2F1FA631A1104194EA59DA039EBA87D80EE7D53839E2DEABCC9AFA8E92C7AB8)

- 点击页面右上角的时间下拉框，可以选定需要查看的时间日期，系统会默认展示所选时间往前30天的销售数据情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/3YCUGVu2TkqWU4tiAxfmFA/zh-cn_image_0000002733369242.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFC38481F6DA50697F7B6ED5D077165FD8F94933AEB63A4E73610FB96345E2FA)

- 点击界面右侧指标的下拉框，可以选择按照“数字商品销量”、“App销量”、“销售额”指标，查看相应的数字商品排行数据。

- 根据上述步骤选定的“数字商品销量”、“App销量”、“销售额”任一指标后，您可以查看相应的“地区”和“设备”贡献情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/YgXoqB51QESSE4-207r7Qg/zh-cn_image_0000002410652901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EEBE12C5DD0B0659EF5880C8211D87DEEC1C98F9D2BF1EDF5709D019C1F526C)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/NVNB_fYwSfyZS0Lp5qRseg/zh-cn_image_0000002410653113.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=0595B7E81513A0701D5B18957E26D4A9B1692F27211DF9DC6B1959D3523A8C35)

#### 销售-产品销量

展开“数字商品服务分析”，进入 “销售-产品销量”页面，可以查看产品销量情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/BKM6vR4kTH-j_wjx50-gvQ/zh-cn_image_0000002410573249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D966F7DC9D5F0511BAD0F165B820A7E80FB6584D2B20421EEB39311D8196EEC)

内容：指商品，内容tab签可查看各种商品的销量及趋势。

地区：按省份识别的商品销量情况。

设备：按照设备类型，如PC/平板等区分的商品销售情况。

内容类型：指应用内购买及应用下载的区分销量情况。

交易类型：指购买、退款等商品数量。

版本：指应用上架的版本下，各版本的总销售情况。

- 数据指标说明。

| 指标名称 | 指标说明 |
| --- | --- |
| 产品销量 | 包含App销量和数字商品销量总和。默认状态下，不包括更新下载的App。 |

- 点击页面左上角“添加分析维度”，可以筛选内容、地区、设备、内容类型、交易类型、版本维度的销售表现，单维度均支持单选、多选，同时支持多维度之间的组合。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/Aoh1cVQOT9ynB_YDTf2zDg/zh-cn_image_0000002377054318.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=49659E3C2C40ED2E587AEBD57D00F850F2ED2EEE2C4008551B6DA82DBDB08125)

- 右上角时间控件支持自定义筛选时间。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/iSsEzOdjRJmBjXy461KT_A/zh-cn_image_0000002377054482.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=60C8F135D5C9C81BE33C5AB0D8F5A84FC3D95081FFDDACF2C5A88A884595D149)

- 指标下方的6个常用维度：内容、地区、设备、内容类型、交易类型、版本。选择不同维度，会展示出对应维度的每日产品销量明细，常用维度可以和过滤器的维度，进行叠加筛选。
  以“内容”维度为例，鼠标停留趋势图，展示当前日期对应的销售明细：商品名称、商品销量和商品销量占比。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/27iBQt1gR0itSdb0sWA-cw/zh-cn_image_0000002410654129.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F96C0893E8199951145D468A31130D1F7D6A40B3336FDDAFD0E9E9FD43A3550)

鼠标停留底部列表，展示产品销量、周期，每个指标右侧都默认展示了变化百分比，即所选周期和上一周期的环比变化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/kPmXF-LaRMqBuDPRcCKpbQ/zh-cn_image_0000002410734125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B234D4D32D7104AA135402EF15B6BDBE3D09648DC596852C9DD0F012B6A0191)点击变化值，将会切换为绝对值进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/7LzgznHhRjOULMfIYCLlDg/zh-cn_image_0000002377214842.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=A36CED45D612827B1E4BD26183C39CB01BBF4A78FD96BC2830FC57F4385C4244)

- 点击趋势图右上角可切换条形图或者折线图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/rGAzZJX-Ti2a71M7zbrV8g/zh-cn_image_0000002377214934.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=003BEBE9CF2758EEF2A1635BC701C6D316ED025FBF44047324D6BAE774486764)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/sTfgvH-7RlKhtEnFZ1opUA/zh-cn_image_0000002377055158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=73DE26938CA6C77C143F7D7D55C3BE9BFA8C4D0F566CC149537251A237978ACB)

- 点击趋势图右上角可切换成按月展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/8ywT2uOERZaV2fov8yhZKg/zh-cn_image_0000002410654657.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ACFCD309D97C0126DE9111BD1262E2E49BB98347D5879348AC1B3995F375ED3)

- 点击趋势图右上角“下载表格”即可下载对应筛选区间的表格。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/GlZc1nDYTZWrmF6gj6Ezow/zh-cn_image_0000002410654941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=C658A2D4957348A9C0DB92FE8E0A94CDB5B8A37FDB38EA22F711C30CAA5611DA)

- 鼠标下拉至底部表格，点击右上角的“下载表格”即可下载对应维度的数据表格。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/w1KbIKLtR2-A5b3aRr1IIw/zh-cn_image_0000002410734941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=547CD22173C9A9E45F6E5BE73A9E18682C7CC80CE07FC5E2CEFEAA814C5DF08E)

#### 销售-销售额

展开“数字商品服务分析”，进入 “销售-销售额”页面，主要展示销售额的具体情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/E1Ps4_BeQnGGoqJy_wEjLQ/zh-cn_image_0000002377215738.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=09894AAE82A66838E14C6821DA10C459F64D8181B3E1D389E98A3831452BB634)

- 数据指标说明

| 指标名称 | 指标说明 |
| --- | --- |
| 销售额 | 向购买App和数字商品的用户收取的总金额，退款金额已从总数中减去。请注意，销售总额不等同于您的收入，收入情况请查看结算报表。 |

#### 订阅摘要

展开“数字商品服务分析”，进入“订阅摘要”页面，可以查看到订阅情况以及持续使用率和转化率的概览。

页面显示衡量数字商品订阅表现的4个数据指标：“有效付费订阅数”、“每日订阅销量”、“每日订阅销售额”、“每日订阅退款金额”。

- 数据指标说明。

| 指标名称 | 指标说明 |
| --- | --- |
| 有效付费订阅数 | 当前处于生效阶段的自动续期订阅总数，不包括免费试用。 |
| 每日订阅销量 | 订阅购买、续期和重新激活总数。不包括免费试用，包括新用户促销价带来的订阅。总数中已减去退款数。 |
| 每日订阅销售额 | 向订阅者收取的总金额，退款已从总额中减去。请注意，订阅销售额不等于您的订阅收入。 |
| 每日订阅退款金额 | 向订阅者退还的总金额。 |

- 点击页面左上角“添加分析维度”，可以筛选不同地区、周期、订阅项目，查看对应的销售数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/ZC1bn878R8i0GgvIvAfjrg/zh-cn_image_0000002410742125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6089FDE7191986DFB50EBC340F272E3CDF6ABA043DEB82038C15E93BD40C7C1)

- 点击页面右上角的时间筛选器，选择想查看的截止日期。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/R6Tbt_4HRE-h_eHdH0Wi4Q/zh-cn_image_0000002377222926.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1764D62109A848F6259A5B2F79D34AA73662EF02DECB1E3B92A16DF8FA299B5)

- 订阅事件趋势图:鼠标停留时候会显示不同订阅事件的类型、数量，同时支持通过右上角的“多项”下拉框进行自由配置事件，配置后的事件类型会在趋势图中进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/tOhjpgXyQrWYT_FLjScPJg/zh-cn_image_0000002377063162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C91F2E0B7B4CBECCDCA1E096D3EBB7FF70D7E54982B0CB12FCAB9DDBB8FF374)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/bjvkL4f8SHaFhKYqQQxCUw/zh-cn_image_0000002410742657.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=65108A86C2B38F5E5C21930D4DF712399C62C19B9D40C0DB5C9F720D31EF711E)

- 查看所选结束日期之前12个月的每月持续使用率和转化率，在下方趋势图中，包含“持续使用率”、“新用户促销转化率”、“自定义人群促销转化率”3个指标，支持鼠标点击横向切换，点击任意一个指标后，下方走势图会进行相应展示，您可以选择不同的指标进行分析查看。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/ZF0FXmysStiF8o_apQs7Vg/zh-cn_image_0000002377223374.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F11B6CA56963FB15444528F6CEA5BACF332D6609FDBD12F6523C8982265DDAB)

- “订阅概览”占比图：统计所选日期当天的有效订阅数，按照订阅状态进行划分，展示订阅数的绝对值和占比。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/-udnWBIoSbeb6Q_mZsZZHg/zh-cn_image_0000002377223626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA96F9C13BAE72AF6D05A239358A769F4F56A2EB236124E2AF46AEF3FBA73498)

- “转化至标准付费订阅”占比图：展示标准付费订阅的所有渠道来源，当前主要有3类，分别为直接支付、新用户促销、自定义人群促销。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/M854M9phTGK1NGfFnzl6Vg/zh-cn_image_0000002410663313.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB13EF9A77C59E2F23CA6DDB1CACA60592279E26AE94082FA94793334345849B)

- “取消原因占比图”统计在过去30天内，所有已取消的订阅中，不同的原因分布。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/guoub3ZRRgWFASF9tO_QDg/zh-cn_image_0000002410743361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=3367E7D9A799FD8EE090C771748FB7CE72480FF48154C9CEDD5B3515E40A6323)

- 查看热门订阅商品的排行，按照有效订阅数量进行统计，其中“标准价格”为截止至所选日期，通过标准价格带来且仍然生效的订阅数。“新用户促销”列为截止至所选日期，通过新用户促销活动带来且仍然生效的订阅数。“自定义人群促销”为截止至所选日期通过“自定义人群促销”带来且仍然生效的订阅数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/xMteGGNMTvGUJwxSLfAOwA/zh-cn_image_0000002377064170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B4AD4D34FD46A31C0DE092AA6AF4C0E36961EBEAAEAF8BEFA6B8E7DDF1FC78D)

- 查看新用户促销排行，此处展示截止到所选日期，通过新用户促销活动产生的订阅数（历史累计）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/ItFZq9XLTn25lvVZAj5U7w/zh-cn_image_0000002377224142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=D280C9F85CF3F9BF130121FC23C658F680582B09C57FE1F4B889FA2DAD56985A)

- 自定义人群促销排行，查看截止到所选日期，历史累计用户兑换次数最多的自定义人群促销优惠。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/jY0GwEULRy6irRmXOd_2vA/zh-cn_image_0000002410743845.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E91ADDBD1502590FC24F7820DF7E6D2366E9547DEE1C7E3711EE753033AFE3F)

#### 订阅-持续使用情况

展开“数字商品服务分析”，进入 “订阅-持续使用情况”页面，可以查看订阅商品的留存表现。

页面显示衡量数字商品持续使用情况的3个数据指标：“持续使用率”、“新用户促销转化率”、“自定义人群促销转化率”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/zkvHW4M9QwSgxs_88-yIqw/zh-cn_image_0000002410664137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=747F9A01433C91143AE808239E7BFD03253357CED77C23F36ED43ED489FE2F1D)

- 数据指标说明：

| 指标名称 | 指标说明 |
| --- | --- |
| 持续使用率 | 过去30天内，实际续期的订阅数量除以预计要续期的订阅数量。 |
| 新用户促销转化率 | 过去30天内，由新用户促销转为标准价格的订阅数量，除以结束新用户促销的订阅数量。 |
| 自定义人群促销转化率 | 过去30天内，由自定义人群促销转为标准价格的订阅数量，除以结束自定义人群促销的订阅数量。 |

- 点击左上角“添加分析维度”，可以筛选不同地区、周期、订阅项目，查看对应的数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/Yr9FNPiAT62HZ_LRfZKSDQ/zh-cn_image_0000002410744181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=684A0D8E0CD7E94BD3830A77240C6F678EA93E128675C7CEEBA07B416BDD7127)

- 点击右侧的时间筛选器，选择想查看的开始日期。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/P8tOfE21QeaacFoG44udog/zh-cn_image_0000002377224798.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BE70C90E9D8BB4CCC6A6824E90D5EBBF225CE481C7D4DCDA3ECDEEA6D258860)

- 查看所选月份连续续期时间段内的持续使用情况，默认展示所有订阅项目，可以结合“添加分析维度”选择特定订阅项目。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/-Suf5Mp4SROugXluQw4o7A/zh-cn_image_0000002410664493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE49F9752698A086F6C628A15887B073E23BC46025BC282E4695F3D91333DE92)

- 标准付费订阅的持续使用趋势可显示在选定的订阅开始月份中连续续期订阅的百分比。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/Ix1jAc5KR9KTbU8NtjDNPA/zh-cn_image_0000002377065166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F626231767B255FF2D7EE41CD4415427FBFA79E8233C829A9DE74916ABD9D92)

#### 订阅-状态

展开“数字商品服务分析”，进入“订阅-状态”页面，可以查看到截止至指定时间的最新订阅状态分布。

订阅状态：指当前生效的订阅关系的订单状态，如新用户促销订单生效中、到期重试中、标准价格的订阅数量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/Ky3A_HnLQ3-kGzQngWzJiw/zh-cn_image_0000002377065290.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D239D4160BDAC73C726FFDEEEC96B9E7D6D22505DD709AFCD6326FF40AE55B2)

- 数据指标说明：

| 指标名称 | 指标说明 |
| --- | --- |
| 有效订阅数 | 截止到所选日期时，处于有效阶段（订阅未结束）的订阅数量。 |

- 点击页面左上角“添加分析维度”，可以筛选不同的状态、订阅项目、保留定价、新用户促销、自定义人群促销、地区。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/c4_fW0x_TSi8kPiyUjgkEw/zh-cn_image_0000002410744633.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=E59AF607E67AE27E19696BD2080FE590C699AE0E2C6D1BE0556624810BBF2BF9)

- 指标下方的3个常用维度：状态、订阅、地区，选择不同的维度，可以查看到对应维度的每日有效订阅数。常用维度可以和过滤器的维度进行叠加筛选。
  1. 状态：
    鼠标停留趋势图，展示当前日期对应的状态情况：新用户促销、计费重试、自定义人群促销、标准价格的有效订阅量和有效订阅量占比。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/1g0Mmim2RLqgwoCi7P5wvA/zh-cn_image_0000002377065342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF463AD88E0B198CA8EAA7C03BD4680BC457FBAE79298E4508A23D16E374BB3F)
  2. 订阅：
    鼠标停留趋势图，展示当前日期对应的订阅明细：不同的付费商品有效订阅量和订阅量占比。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/kEo1-AQDTcSQb_K8aOmj9g/zh-cn_image_0000002410744893.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=69C40B6EB6751148C9C3B102F7DBA96C637609820523829E578A79236534B5F7)
  3. 地区：
  鼠标停留趋势图，展示当前日期对应的有效订阅明细：地区、产品销售额有效订阅和占比，排名10以后的数据都会归到【其他】里面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/85Csmr7ERqKRR4qUo4xc1Q/zh-cn_image_0000002377225522.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=17F882849A12489B597C827D4E9DA076076FED5BADC502B8F5E31CACFBE973F9)
  默认展示10条记录，超过10条以后就显示“查看更多”按钮，点击以后拼接10条，以此不断纵向展开。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/gy0oIGHgSa-6k3hmwGWvmA/zh-cn_image_0000002377065806.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=B03F6CE4965851C83A38B2F0E1D453A3A3391740635DBDDA5366BD0E5DBC6BC9)

#### 订阅-事件

点开“数字商品服务分析”，进入 “订阅-事件”页面，可以掌握订阅商品的动态变化情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/JMYvWUXtQQ2sliMu2buGfQ/zh-cn_image_0000002410665437.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=99C31CAF286D60FE955DF35B2B218C285D4784D95B01D73671EE3FDEECD7028E)

- 数据指标说明：

| 指标名称 | 指标说明 |
| --- | --- |
| 订阅事件数 | 订阅发生变化的事件次数，如取消、续期的事件次数。 |
| 事件 | 指用户侧发生的，影响订单状态的动作。 |

- 点击页面左上角“添加分析维度”，可以筛选不同的事件类型、订阅项目、周期、新用户促销、自定义人群促销、地区、当前状态、先前状态、保留定价、取消原因。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/kSJ1giIhS_28twlACAL0Ow/zh-cn_image_0000002397652897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=6722DFEFFC40458D093443B50EEC453CFF79F810240D5203894DBCC13D73659D)

- 指标下方的4个维度：事件类型、订阅、周期、地区，选择不同的维度，可以查看到对应维度的每日事件数。常用维度可以和过滤器的维度进行叠加筛选。
  以“事件类型”为例，鼠标停留趋势图，展示当前日期对应的订阅事件情况：不同事件类型的订阅事件数和占比。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/E6c4cKjaRtK40gdEpyPtgw/zh-cn_image_0000002410745397.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=875C21B2B4253BD19D7E3F3E718C9322965838E4952D4D81691358FD4E223C38)
