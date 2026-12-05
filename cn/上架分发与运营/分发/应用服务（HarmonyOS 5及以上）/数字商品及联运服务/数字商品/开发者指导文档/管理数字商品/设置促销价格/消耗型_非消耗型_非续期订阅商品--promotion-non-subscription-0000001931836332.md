---
title: "消耗型/非消耗型/非续期订阅商品"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/promotion-non-subscription-0000001931836332
fileName: promotion-non-subscription-0000001931836332
lang: cn
section: "上架分发与运营 > 分发 > 应用服务（HarmonyOS 5及以上） > 数字商品及联运服务 > 数字商品 > 开发者指导文档 > 管理数字商品 > 设置促销价格"
updated: "2026-10-16 01:26:22"
---
# 消耗型/非消耗型/非续期订阅商品

在HarmonyOS应用数字商品服务中，针对消耗型/非消耗型/非续期订阅商品，支持您设置两种订阅优惠类型，包含自定义人群促销、设置商品的临时价格调整计划。

**自定义人群促销：**

请提前在商品管理系统中针对商品设置自定义人群促销价格，由您自行根据用户画像判断用户是否满足促销优惠条件。在发起购买前，通过调用查询商品信息接口，获取[promotionalOffers](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-iap#section446812293465)，查询该商品的优惠活动信息；在最终发起购买时，通过将优惠活动信息（[promotionalOfferId](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-iap#section1340120344598)）传递到华为IAP Kit，最终将优惠活动信息展示给用户。

自定义人群促销规则：

每个商品最多可设置10个有效的自定义促销价格（与设置的优惠标识一一对应），由您自行决定每一位用户可使用的次数（非消耗型商品购买后终身有效，用户只能购买和享受一次促销）。

**设置商品的临时价格调整计划**：如果想在一段时间内针对特定国家/地区的所有用户展示统一的促销价格，可设置该商品的临时价格调整计划，设置开始和结束日期以及对应国家/地区后，该促销价格届时将对该国家/地区的所有用户展示和生效。

#### **设置促销价格**

支持开发者自定义人群并设置促销优惠，一个商品可以设置不同的促销价格。

1、登录HarmonyOS 开发者中心，选择“应用管理”。

2、在应用列表中点击需要设置促销价格的应用。

3、在左侧导航栏中，选择“产品运营 > 商品管理”。

4、在商品列表中，点击待设置订阅优惠的非自动续期订阅商品对应“操作”列的“编辑”。

5、在商品编辑页面，选择“查看编辑”选项。

6、在商品价格页面，点击“设置促销优惠”。

7、看到如下弹窗，请继续点击“设置促销优惠”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/bjvYnUA8RN20w7FlbZVJ7g/zh-cn_image_0000002366483272.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=C48867D1D078E1B6517B4F5FEFAAD392450695E37D53591E6444A99AD574C3E4)

8、继续设置促销活动名称、促销优惠标识符以及开始/结束时间，完成后请点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/XYTCb0m0T3SDikNtfrCTfA/zh-cn_image_0000002366483460.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EA96E0D7B5E8152E56C80D4EC0EB5EE81EEFF6C92BA8D95F582E2E75AC542A8)

- 最多支持设置10个有效优惠标识符。
- 同一国家/地区在同一时间段可以设置不同促销价。
- 优惠标识符用于区分不同优惠促销，且在当前商品下唯一，最大长度64个字符，需满足[0-9a-zA-Z]，可包含特殊字符。

9、设置参与促销活动的国家/地区，设置完成后点击“下一步”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/zF1n9yisQjeRpmQesQB_nQ/zh-cn_image_0000002399966761.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DA3B38582BEAFEA8EF3CB5F8E4CC8EC47637305CD8C581FB46AF9028540C821)

10、可对所有区域的价格进行确认或修改，确认后点击“完成”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/jJeF7vTpSeibwmqDK8a_vg/zh-cn_image_0000002405570077.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9436F8A4E1E9721B4024D11493E5F82BB2D7FF6F74639EFB6ECAD83125520123)

设置促销价和调整价格时，促销价需低于原价。

11、点击“完成”后，跳转回活动列表页。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/9azcvJqYRRKPYbRJp8iFRw/zh-cn_image_0000002405690281.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=66A41E11FAD437DB263458ADA20C21547C5B09E63DA73FFC90CF03712AB795C5)

12、可查看促销详情信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/5DoJOwU5QY2Ncj-nbw4Euw/zh-cn_image_0000002405570981.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=74CCA0BD035BF9F02A70125F93536070F5A119B32FCED2C6D4CA74F674CA77D3)

13、如需结束促销活动，点击“立即结束”按钮，弹出确认结束弹窗，点击“确认”即可结束商品促销活动。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/73CtaENTSFOWkQF4c0iaGg/zh-cn_image_0000002372012544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B3BA9C41FCD44C73170B894B986E0CF2AFC3EDF32469172B64EED70BB6B5589)

如有冲突时间段、国家、价格，可通过修改促销价或删除冲突的未来价格调整计划。
