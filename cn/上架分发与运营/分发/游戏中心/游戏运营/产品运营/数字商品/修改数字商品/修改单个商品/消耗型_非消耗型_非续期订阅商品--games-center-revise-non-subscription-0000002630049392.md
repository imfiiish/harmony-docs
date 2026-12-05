---
title: "消耗型/非消耗型/非续期订阅商品"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/games-center-revise-non-subscription-0000002630049392
fileName: games-center-revise-non-subscription-0000002630049392
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏运营 > 产品运营 > 数字商品 > 修改数字商品 > 修改单个商品"
updated: "2026-11-05 12:42:22"
---
# 消耗型/非消耗型/非续期订阅商品

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 在应用列表中点击需要修改商品的应用。
3. 在左侧导航栏中，选择“产品运营 > 商品管理”。
4. 在商品列表中，点击待编辑的非订阅类商品对应“操作”列的“编辑”。
5. 可修改商品基本信息和审核信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/7G1mblH3RaWS4smCKiKG_A/zh-cn_image_0000002447117105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3FDFCEAA606530DBCDF9888D3A07FAAC73E9B3B923691C5FCFB2B700EF487E7)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/liHx2PIqTkmQrzCjm2782g/zh-cn_image_0000002447237093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=565D978FF070CBA2D90CA3D2FC2DF0E21539216EDF6D6D56CC08152AC4B106CF)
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/DfU7CeHySFiLLcGsmpR1PQ/zh-cn_image_0000002735964302.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D6B18C806C0707320D23A57FD26F5C59B44AB7FED04E8C56751DB18F416888B)

b）选择“全球自定价格调整”，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/c8ECZ8KuSu6f1IUOJZoR0A/zh-cn_image_0000002447117705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1BEE2F30E0EBEF853911A3166E84C94437F4FCAD043B61081778881D3845633)

c）设置价格调整计划标识和生效起始日期，完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/bNps-zl0RS6VuF6uENHeag/zh-cn_image_0000002447117749.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=B19E630F5313F3A54EB8B6BA0C31221ADC8B892CA55DA5B7D94C4B738B83411C)

价格调整计划标识：主要用于开发者标识此次价格调整的目的，用于后续复盘查看时作区分。

价格调整的生效日期：最早可选择当日，最晚可选择下一个日历年的最后一天。

d）修改“汇率换算基准价格”，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/CE3quDutScqzkPK7uYQOSA/zh-cn_image_0000002447118021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=40E2BE1C2ACCCD7D38C47F9325F755E757423DBD1055AEC096F2A6E7ACBAA24F)

e）查看价格调整冲突，如有问题，您可以返回上一步进行修改；如您确认价格调整冲突无影响，则点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/uzX3NCblTbmNJ0n9oc0IJQ/zh-cn_image_0000002413559322.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FB4065E2427AF20986EA4ADF79F6330434CE6F421FBBEA896DABA989AA98E57)

f）确认价格调整，完成全球自定价格调整设置。

#### **设置数字商品临时价格调整**

a）在“商品价格”页面，点击右上角“设置价格调整”。

b）选择“临时价格调整”，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/kom2iTmSSvC3UazZofJNHw/zh-cn_image_0000002415978712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=A11F908C6C9231D500DAC9B0D110E91D73CD0FB033BDCE592BD9F138C4BB6269)

c）设置价格调整计划标识和价格调整的开始/结束日期，完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/7s4WhMnTRkG3B8Lin_RNnA/zh-cn_image_0000002415978804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=10325822C8BC5CE474D7FEFA13616FA8A32BD1D81B6233D9D330FA658708E7C9)

价格调整计划标识：主要用于开发者标识此次价格调整的目的，用于后续复盘查看时作区分。

价格调整的开始/结束日期：开始日期最早可选择当日，最晚可选择下一个日历年的最后一天，临时价格调整的时间跨度最长为1年。

d）选择价格调整生效的国家/地区，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/AnX3GMnNSpGkAhx4ba6lIg/zh-cn_image_0000002449457953.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=50CD1895E74EE5C1FAD344FB80B30C9405A5063E22644865180B1FA0B86A1FF4)

e）修改“汇率换算基准价格”，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/eSjwmQqrQm6Xpdvt0ABLOA/zh-cn_image_0000002415818964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=940488BF80555269CF4F10F050C9CF052887BFB70562C52EA650C5CA1DD4A735)

f）查看价格调整冲突，如有问题，您可以返回上一步进行修改；如您确认价格调整冲突无影响，则点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/HhU76UfWSFi4ARsqTEd8OA/zh-cn_image_0000002449417925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2B87B2C5B06D762CD00EDCAC5E7266C0664D53458ADA65C3F632E3D38E33D9F)

g）确认价格调整，完成临时价格调整设置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/iuYNaQehQIKbYsy0UNI02w/zh-cn_image_0000002449458017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC3B1A2E34D60D5AC1274FA24B9305E16D982802482680353D91F9A5BB2D3055)

#### **修改数字商品当前生效价格**

a）在“商品价格”页面，点击右上角“编辑”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/rrJtIqFuSAWz9a1gE_RVdA/zh-cn_image_0000002415819048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=04AC8F98FE7CD2311A7CEA14F9DD77EAA438156E0B72345BC49E67B0C7726B8E)

b）修改“汇率换算基准价格”，勾选排序规则，在列表中选择使用汇率刷新价格的国家/地区，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。

- 当进行切换“汇率换算基准价格”选项（含税或不含税）时，如果此商品存在已设置的价格调整计划，修改数字商品当前生效价格将自动清空所有未来的价格调整计划，保存后此商品定价将立即生效。
- 当华为数字商品服务新增上线国家后，如果开发者未重新确认保存商品价格，新上线国家的价格会受到汇率变动而变动（已上线国家价格不受影响）。只有当您重新确认保存商品价格后，新上线国家的价格才会固定下来，不再受汇率变动影响。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/ry5lSz4NRyCZNORpzIicug/zh-cn_image_0000002415978904.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=761D590E77C46B4B15A0A88D82F9D6FB075594664A2EA98679D8B4AFAA41D5C2)

#### **查看或编辑国家/地区未来价格调整**

a）商品当前价格页面，选择想要查看的国家/地区，点击“查看”。

b）如需删除已设置的价格调整，可点击“删除”并确认。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/v0qyxUuVSFy4zXIcTtrhrQ/zh-cn_image_0000002449458125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=540AE39B60B9172F20BB69964D9258FC8F1063ED1557591D6163742AAE4F5523)

c）完成修改后，点击“保存”或“提交审核”。

已通过审核的数字商品，如果仅修改其价格和商品销售范围，则无需重新提交审核，新价格和新的商品销售范围立即生效；如果还修改了其他基本信息或审核信息，则需要再次提交审核，数字商品方可生效。
