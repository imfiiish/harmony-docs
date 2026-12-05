---
title: "私域推广"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/digital-product-promotion-0000002270335466
fileName: digital-product-promotion-0000002270335466
lang: cn
section: "上架分发与运营 > 分发 > 应用服务（HarmonyOS 5及以上） > 应用推广引擎 > 数字商品服务"
updated: "2026-10-16 01:26:12"
---
# 私域推广

#### 概述

数字商品服务为了帮助开发者更好地实现应用增长和商业价值，为开发者提供全生命周期服务，实现多路径用户、收入、经营能力增长，推出一站式的应用推广引擎，提供应用全域增长能力。开发者可以在应用推广引擎上使用数字商品全域推广能力以及一站式管理数字商品服务全流程。

#### 创建商品推广任务

- 您可以通过“应用推广引擎”首页点击进入“数字商品”后，点击“推广管理”页面， 进入数字商品管理台。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/WJJnsGhSQBy67jfuOkPBxQ/zh-cn_image_0000002441238645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=574340AB85D225271BAE63F1F68DEFD8E9829E964D160F0A5005604EF65B8A31)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/XlHTJj6-Tiq1i5jN_CtTKw/zh-cn_image_0000002441239253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6093A5F868AE6CC2B990CDC338E1388B16CD3350E2C93EE19120C04E064BCE5C)

1.仅支持已签署数字商品服务协议的HarmonyOS应用（不支持元服务&Android应用），请在HarmonyOS 开发者中心内开通应用内购买后使用。

2.如登录账号为主账户，旗下在HarmonyOS 开发者中心创建的所有应用均默认为【推广已授权的应用】。

3.如登录账号为协作者账户（子账户），需通过主账户应用授权后，即可支持数字商品推广任务管理。

- 点击推广管理页上的“新增任务”按钮，打开推广任务详情页面，支持创建商品推广任务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/le-gNouSQLSAyOr-aKX1oQ/zh-cn_image_0000002441307697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=89A930EAE820E6A5554FF9DD77A6735F3FC6CAF602D487396BF5196EA728CD2B)

- 选择您要推广的应用，填写基础信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/GQMzTk9PT6aKgDqSRhRAkg/zh-cn_image_0000002441307733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E70B2288076295BCEF4588009C32D6647FF35AC8D9BA7DE132AA065CC31CBCB)

1.任务名称：长度不超过50个字符，超过字数将不允许输入；且不支持特殊字符。

2.推广场景：默认选择"数字商品私域推广"。

3.推广时间：

- 推广时间可选长期投放或自定义选择日期，如果选择长期投放则该任务审核通过后即生效。

- 如果点击选定日期，支持选择跨度最长一年，支持最早选择今天开始。

如存在时间冲突的推广任务（删除状态除外），请调整推广时间后再试。

- 点击 “新增推广卡片”按钮或列表中“编辑”按钮，在所有该应用当前生效状态的商品中选择要推广的商品，并填写推广信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/-9HKgPaDQK6KkjsXKQ7dmw/zh-cn_image_0000002441244457.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0203DDE404BB69ECEE9D01ACBB8238CE1C32719B3DD263BDE893B694F1671A4)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/GWvAWcVST1eh03CEHxBIQg/zh-cn_image_0000002441324829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=F378B5D6ECAF29563B5391FDEB56F96A7C5542C1593717292540D7AB76B7A802)

| 推广卡片设置项 | 说明 |
| --- | --- |
| **创意名称** | 用于标识该推广卡片创意，便于您后续进行管理，不会展示在应用市场上。建议包含该推广卡片内容关键词（如功能/场景/营销节点等），长度控制在50个字以内。 |
| **创意素材** | 将作为该商品内容的展示图展示在应用市场上，建议包含购买该商品后可解锁的应用内容/权益以及高辨识度视觉元素（如品牌LOGO、应用内核心功能和内容等）。为了避免与系统里的商品定价不一致，请勿在素材图片上标注价格。请上传PNG、JPG或JPEG格式文件，尺寸为1920*1080像素，大小不超过1MB。 |
| **资质证明** | 如创意素材涉及肖像权、商标或第三方版权内容，请上传内容权利人的有效授权书，资质文件需包含授权方、被授权方、授权范围及有效期等。请上传JPEG、JPG、PNG、BMP、PPTX、DOCX、PDF、MP4、GIF或ZIP格式文件，大小不超过50MB，若有多个证明材料请打包上传。 |
| **推广文案** | 此文案将展示在上述素材图下方，帮助用户更好地理解该商品内容，建议用1-2句话突出该商品的解锁权益与核心价值，最长不超过100字符。为了避免与系统里的商品定价不一致，请勿在推广文案中标注价格。 |
| **购买直达Deeplink** | 建议填写能自动拉起应用内展示该商品的页面链接，以便当用户在应用市场内点击该商品推广卡片上的购买按钮后，可以直达该页面，并在应用内完成后续的购买操作。 |
| **转换后****Deeplink** | 系统将基于您填写的Deeplink自动生成携带商品ID的转换后标准链接，当用户在应用市场里点击购买时会打开该链接。您可以扫描二维码验证转换后的跳转链接的准确性和效果。 说明： 转换后的参数会进行URL编码，如果您的链接携带了参数，使用时请进行URL解码后再使用，例如：购买直达Deeplink为https://link.helloworld?url=https://www.test.com/vip/index?key=value，转换后Deeplink为https://link.helloworld?url%3Dhttps%3A%2F%2Fwww.test.com%2Fvip%2Findex%3Fkey%3Dvalue&productld%3Dtest_product，拿到的url为https://www.test.com/vip/index?key=value，productld为test_product。如果您修改原deeplink后需要再次点击“转换”后保存。 |

请勿在素材图片和推广文案中标注价格。

请注意图片安全区域展示，重要信息即安全区要在白色蒙层里。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/F1X5N58XS0uX7tjfUsbseA/zh-cn_image_0000002359096793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9F6E86D62A4A159622051B03FFD7CCDF6E405EEFC8DD18284BABA011709CE48)
