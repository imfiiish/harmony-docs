---
title: "消耗型/非消耗型/非续期订阅商品"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/revise-non-subscription-0000001931836328
fileName: revise-non-subscription-0000001931836328
lang: cn
section: "上架分发与运营 > 分发 > 应用服务（HarmonyOS 5及以上） > 数字商品及联运服务 > 数字商品 > 开发者指导文档 > 管理数字商品 > 修改数字商品 > 修改单个商品"
updated: "2026-10-16 01:26:26"
---
# 消耗型/非消耗型/非续期订阅商品

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 在应用列表中点击需要修改商品的应用。
3. 在左侧导航栏中，选择“产品运营 > 商品管理”。
4. 在商品列表中，点击待编辑的非订阅类商品对应“操作”列的“编辑”。
5. 可修改商品基本信息和审核信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/1X459ZapS4SM1xEiKxkncg/zh-cn_image_0000002447117105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BF7A5F0A8A0EFDFCE751F34A23D5E26B2A6535A34812EC59A78775CA76C6C15)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/HpKZlXI1RfKnzTGKrOaaPw/zh-cn_image_0000002447237093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=103EEC410C3D22028DA6FBF06A65E5CB6592AFC30EC33DFC9D29DE8E3BCA78FD)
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/VYc9mIAOQFe-rakgWVcGRw/zh-cn_image_0000002735964302.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC1C0ADABBDA400C27E8D77E129F29AAD810DE6F62562F827408BBBEE2604D86)

b）选择“全球自定价格调整”，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/41nbgoh0TxumlflPbIzh_A/zh-cn_image_0000002447117705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFC51978D6062125927554D232C81ECED2169F0AAF04C338ECA76193B719BAFC)

c）设置价格调整计划标识和生效起始日期，完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/R6mOEyonQhm99quX9PFpPA/zh-cn_image_0000002447117749.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=CABBF3AE8DAFD3D12B453915C6EA1B5F7B4F259EB664587A229B02CA0CF2A9FE)

价格调整计划标识：主要用于开发者标识此次价格调整的目的，用于后续复盘查看时作区分。

价格调整的生效日期：最早可选择当日，最晚可选择下一个日历年的最后一天。

d）修改“汇率换算基准价格”，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/MWfInetFTz6xlt84ay4_Vg/zh-cn_image_0000002447118021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA51B6C3E818165AFCEDC93CD4C6662312742538C16817155EE0010DC431B291)

e）查看价格调整冲突，如有问题，您可以返回上一步进行修改；如您确认价格调整冲突无影响，则点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/Hc0NuVpZSGyNG70Od2y2cA/zh-cn_image_0000002413559322.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=3612908D5A66866251F0AF329A5D0A81ECAF7D5A8D9200D3B762C5E8388939B1)

f）确认价格调整，完成全球自定价格调整设置。

#### **设置数字商品临时价格调整**

a）在“商品价格”页面，点击右上角“设置价格调整”。

b）选择“临时价格调整”，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/91yQMz0SSh2q1GNnvayFnA/zh-cn_image_0000002415978712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=09BDD6EB3F7948FE5408038D1A5B84076295CF5B6167AD00E1A76E715655EEF3)

c）设置价格调整计划标识和价格调整的开始/结束日期，完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/eC8WIUIsQqywHRXUECbfUA/zh-cn_image_0000002415978804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=99350E6B2E69AB8B0409E3FAF0B6773C2D2F1C66DA531433CD6A251B00CCF793)

价格调整计划标识：主要用于开发者标识此次价格调整的目的，用于后续复盘查看时作区分。

价格调整的开始/结束日期：开始日期最早可选择当日，最晚可选择下一个日历年的最后一天，临时价格调整的时间跨度最长为1年。

d）选择价格调整生效的国家/地区，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/daWogNQ6SKOpUicLYWhYiA/zh-cn_image_0000002449457953.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=A122DF93781628DC15231BFB78F25C2315B4DE0A123630C1E923ECF10D913B0A)

e）修改“汇率换算基准价格”，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。完成后，点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/gcwMmzV4RJ-YwfY3feD_OQ/zh-cn_image_0000002415818964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDF34BC469EAEC1A8D6F1B34D317C4329533F8959391C48462799D03B094D042)

f）查看价格调整冲突，如有问题，您可以返回上一步进行修改；如您确认价格调整冲突无影响，则点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/_k1EZpXcTnCKw-5cxrJXNA/zh-cn_image_0000002449417925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=00F7B46B81C21F53D543D6368DB78EE890B0FF1CD46E9282A1146BD25A3B33C1)

g）确认价格调整，完成临时价格调整设置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/v27k8SJsSYO_LARCZL5DAg/zh-cn_image_0000002449458017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAFC3E8A8E4946A4E1BDCE1699262367427AB43832D47C0E93659DC6C46D6702)

#### **修改数字商品当前生效价格**

a）在“商品价格”页面，点击右上角“编辑”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/RoZaRx2EQtiRBa1YiRr-ZQ/zh-cn_image_0000002415819048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=60A66BAB998999AC553A53A1419E8603DC9653828E9E7B5FC314C988C1FB7573)

b）修改“汇率换算基准价格”，勾选排序规则，在列表中选择使用汇率刷新价格的国家/地区，点击“刷新”同步更新商品价格。如果您需要对指定国家/地区的商品价格进行调整，还可以手动填写来修改该国家/地区对应的商品的用户支付价格（含税）。

- 当进行切换“汇率换算基准价格”选项（含税或不含税）时，如果此商品存在已设置的价格调整计划，修改数字商品当前生效价格将自动清空所有未来的价格调整计划，保存后此商品定价将立即生效。
- 当华为数字商品服务新增上线国家后，如果开发者未重新确认保存商品价格，新上线国家的价格会受到汇率变动而变动（已上线国家价格不受影响）。只有当您重新确认保存商品价格后，新上线国家的价格才会固定下来，不再受汇率变动影响。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/INzgg--IQjmc9JtPODJlrQ/zh-cn_image_0000002415978904.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=57CE4AFBBCB5B4CEE81040A61F697DE85ED6B405688336D07B9DBD225EA218EC)

#### **查看或编辑国家/地区未来价格调整**

a）商品当前价格页面，选择想要查看的国家/地区，点击“查看”。

b）如需删除已设置的价格调整，可点击“删除”并确认。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/RPNjcuayRdae9LeqsKTxhw/zh-cn_image_0000002449458125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=56A3D1F9EE06C6FA3FA2C12AD82CCA32FBAF96B010D6C6478516E8A557E4B691)

c）完成修改后，点击“保存”或“提交审核”。

已通过审核的数字商品，如果仅修改其价格和商品销售范围，则无需重新提交审核，新价格和新的商品销售范围立即生效；如果还修改了其他基本信息或审核信息，则需要再次提交审核，数字商品方可生效。
