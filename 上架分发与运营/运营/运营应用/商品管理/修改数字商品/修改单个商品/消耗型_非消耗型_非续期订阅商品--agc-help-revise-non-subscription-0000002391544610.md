---
title: "消耗型/非消耗型/非续期订阅商品"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-revise-non-subscription-0000002391544610
fileName: agc-help-revise-non-subscription-0000002391544610
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 商品管理 > 修改数字商品 > 修改单个商品"
updated: "2026-10-09 13:46:09"
---
# 消耗型/非消耗型/非续期订阅商品

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 在应用列表中点击需要修改商品的应用。
3. 在“运营”页签下的左侧导航栏中，选择“产品运营 > 商品管理”。
4. 在商品列表中，点击待编辑的非订阅类商品对应“操作”列的“编辑”。
5. 可修改商品基本信息和审核信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/0v1FcVLCSXi64WZUP-2woA/zh-cn_image_0000002447117105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=79BD5ABB610FDA6E54141B568565017D803AA0718172E7E5B204E33B0AB74329)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/PDY7dTI0QGqaGvI9wMzT1Q/zh-cn_image_0000002447237093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=74CD350C3A39D84E6440149FC808706D6799A0529F19AF81B7871A26050CFCAE)
6. 如需修改商品销售范围。在商品编辑页面上点击 “修改销售范围”。
  - 商品销售范围：决定商品可供用户购买的国家/地区，修改销售范围至少选择1个销售国家/地区。
  - 新国家或地区：鸿蒙应用市场会对未来新增的国家或地区自动提供您的商品，届时以您设置的全球商品定价为准，您可以选择是否在新国家或地区销售。
  - 当前鸿蒙应用数字商品服务的销售范围仅支持中国大陆，如后续新增国家或地区时，您希望商品自动支持在新国家或地区销售，请保持勾选“新国家或地区”选项。
  - 如您的订阅商品正在生效中，移除原销售国家/地区后，原销售国家/地区的用户将无法购买，生效中的现有订阅者将无法续期。
  - 如消耗型/非消耗型/非续期订阅商品正在生效中，移除原销售国家/地区后，原销售国家/地区的用户将无法购买。
7. 如需修改商品价格，点击商品编辑页面的“查看编辑”。
8. 修改商品价格。
  **全球自定价格调整：主要使用场景为针对该商品设置新的全球定价，并在未来某个时间点开始持续生效**。仅支持设置生效日期、不支持设置结束日期，不支持设置特定国家/地区，价格调整设置后，全球国家/地区对应的商品价格会在生效日期开始自动刷新为新价格。
  **临时价格调整：主要使用场景为针对商品在特定国家或地区，设置一段时间的促销价或临时涨价**。支持设置价格调整的开始和结束日期，以及生效的国家或地区。价格调整设置后，所选国家/地区对应的商品价格会在生效时间段内自动刷新为新价格；价格调整期结束后，将会恢复到原价格。
  **修改数字商品当前生效价格：**商品详情页-点击查看编辑商品价格-进入商品价格列表页-点击右上角“编辑”按钮。**编辑此处商品价格为当前立即生效、且无结束日期的“价格调整”。**

#### **设置数字商品全球自定价格调整**

a）在“商品价格”页面，点击右上角“设置价格调整”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/xuVJo5_cSrqGksof1QHG4A/zh-cn_image_0000002735964302.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=745569DE2B9DD4179E1A157CD9A1DB01284994C9F26E186FAFAE563083428BE4)

b）选择“全球自定价格调整”，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/XNY3xYjESliGFAV4fQTGHw/zh-cn_image_0000002447117705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=305AE10BF0CC71309EFF273561636841F3AC4BDB364683992501C395ED74D38A)

c）设置价格调整计划标识和生效起始日期，完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/Ch3iDIYQSsiopV5XNQQTTw/zh-cn_image_0000002447117749.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=39ED96519D5BCC57C57BFE73718C6F177DFD9A8695104F3181764F2ECE41F6FF)

价格调整计划标识：主要用于开发者标识此次价格调整的目的，用于后续复盘查看时作区分。

价格调整的生效日期：最早可选择当日，最晚可选择下一个日历年的最后一天。

d）修改“汇率换算基准价格”，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/LXu-k1y0RziAX0SKABEHpw/zh-cn_image_0000002447118021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B8E2461903C9FEF4873236FE631F5D0CB4E65C4BC27380D677949E5E593D6C6)

e）查看价格调整冲突，如有问题，您可以返回上一步进行修改；如您确认价格调整冲突无影响，则点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/BpBQTCS4S06UgBvo18J_vQ/zh-cn_image_0000002413559322.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=892194DC3FB351CA0C7F71B11930A7F9D46DE1706A00E526085900152BB2ACFF)

f）确认价格调整，完成全球自定价格调整设置。

#### **设置数字商品临时价格调整**

a）在“商品价格”页面，点击右上角“设置价格调整”。

b）选择“临时价格调整”，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/p6lvCYntSIWplvK4ypLuRQ/zh-cn_image_0000002415978712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=169C0F72CDA7738381F5467AAFFD1116A95EAB0B354934F66E472021A622927F)

c）设置价格调整计划标识和价格调整的开始/结束日期，完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/kiXPxAS0SKGtVfsQG9gktw/zh-cn_image_0000002415978804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFD41D35DDBA5210B6D85CB5D296A84338DDD70A7E41BCFB39B28828055FE872)

价格调整计划标识：主要用于开发者标识此次价格调整的目的，用于后续复盘查看时作区分。

价格调整的开始/结束日期：开始日期最早可选择当日，最晚可选择下一个日历年的最后一天，临时价格调整的时间跨度最长为1年。

d）选择价格调整生效的国家/地区，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/ogyr3W1aSfK0xJHGVAZ16A/zh-cn_image_0000002449457953.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=786C69613EDB130A6E03D023DCAB86116FED83C68DE82F2E699AD33535F0549C)

e）修改“汇率换算基准价格”，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/jtqIj7-JTrK1vdTSnBzspA/zh-cn_image_0000002415818964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE7021C3B12A5CC8BA255B1E6E27C0E47E7D1F4EE4A04C9CA210184DDFC04700)

f）查看价格调整冲突，如有问题，您可以返回上一步进行修改；如您确认价格调整冲突无影响，则点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/rEqHuWDNRUe-YCq6z-8sww/zh-cn_image_0000002449417925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=820B96F1543439139CAA88B85E0AE274447FBBCD33E8FFED856CE208C127D63D)

g）确认价格调整，完成临时价格调整设置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/X7LNpdBKRSG2xQjMDyc-kA/zh-cn_image_0000002449458017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=551D5006675E54E92584FE66B1AA54102A75B4B54A205342DACFE541554A2B5F)

#### **修改数字商品当前生效价格**

a）在“商品价格”页面，点击右上角“编辑”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/IWvd3XG2S0ygJ4pLYfBKEg/zh-cn_image_0000002415819048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=804DE610C96A6FD48AB945C7B318641210820DE420E56EF68DF185046362935A)

b）修改“汇率换算基准价格”，勾选排序规则，在列表中选择使用汇率刷新价格的国家/地区，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。

- 当进行切换“汇率换算基准价格”选项（含税或不含税）时，如果此商品存在已设置的价格调整计划，修改数字商品当前生效价格将自动清空所有未来的价格调整计划，保存后此商品定价将立即生效。
- 当华为数字商品服务新增上线国家后，如果开发者未重新确认保存商品价格，新上线国家的价格会受到汇率变动而变动（已上线国家价格不受影响）。只有当您重新确认保存商品价格后，新上线国家的价格才会固定下来，不再受汇率变动影响。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/pMhov1YpTwKc0gtgOzveww/zh-cn_image_0000002415978904.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB83A51CA379A12209682956B672D0C4395B01226BB86B0D472348844C406FEB)

#### **查看或编辑国家/地区未来价格调整**

a）商品当前价格页面，选择想要查看的国家/地区，点击“查看”。

b）如需删除已设置的价格调整，可点击“删除”并确认。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/8-Th5uoARd6jsZvrUN5QEw/zh-cn_image_0000002449458125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFA77F73BEEF3A7655A85BE3039FB5D0FD56690E5043227D606F8AC8E8F65A08)

c）完成修改后，点击“保存”或“提交审核”。

已通过审核的数字商品，如果仅修改其价格和商品销售范围，则无需重新提交审核，新价格和新的商品销售范围立即生效；如果还修改了其他基本信息或审核信息，则需要再次提交审核，数字商品方可生效。
