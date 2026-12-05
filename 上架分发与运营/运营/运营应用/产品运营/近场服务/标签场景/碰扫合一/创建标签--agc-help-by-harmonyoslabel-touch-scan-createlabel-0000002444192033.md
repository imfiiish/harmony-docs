---
title: "创建标签"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-by-harmonyoslabel-touch-scan-createlabel-0000002444192033
fileName: agc-help-by-harmonyoslabel-touch-scan-createlabel-0000002444192033
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 标签场景 > 碰扫合一"
updated: "2026-10-09 13:46:31"
---
# 创建标签

#### 前提条件

1. 您已开通近场服务权限。
2. 您的应用/元服务已成功创建应用链接/创建元服务链接。

#### 创建应用标签

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 选择目标应用后，左侧导航栏选择“推广运营 > 增长运营 > 近场服务 > 标签服务”。
3. 在标签服务主界面，点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/AIkNfG0GT8S59T-SYmQW0g/zh-cn_image_0000002748529391.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1B33966ACA72CA4306CE8E5C492BDBD053EAFDA36F82468870DFD97F4AC6104)
4. 进入“新建标签”页面，选择“碰扫合一”标签类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/Ax3H83slSKip9MpYA7nx5A/zh-cn_image_0000002748529389.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DEB3877DFE9B79AE1883217FF18A3898A13A124CD010C85E3017E8448E19694)
  | 模块 | 配置项 | 填写说明 |
  | --- | --- | --- |
  | 基本信息 | 标签名称 | 填写应用标签的名称，长度为0~128个字符。 |
  | 选择链接名称 | 您可以选择在App Linking中已成功发布且关联本应用的应用链接。如果链接数量较多，您可以输入关键词进行模糊筛选。如果您还没有成功发布应用链接，可点击页面的“去创建”跳转至“App Linking > 应用链接”页面，[创建应用链接](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp#在agc为应用创建关联的网址域名)。 |  |
  | 域名 | 当您选中具体的应用链接名称后，系统会自动显示该链接的域名。 |  |
  | 服务路径 | 如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义域名路径，长度为0~256个字符。 例如：/path1/path2/path3 |  |
  | 自定义参数 | 如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义参数，长度为0~256个字符。 需要按key=value的键值对形式输入，多个键值对之间以“&”分隔。 例如：key1=value1&key2=value2&key3=value3 |  |
  | 跳转链接预览 | 当您录入域名、服务路径、自定义参数时，系统会实时拼接完整的跳转链接，服务路径与自定义参数间以“?”相连。您可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/-tMp7C_bQWSSdU67l_Co2w/zh-cn_image_0000002719089494.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEB5527C2C9CA73A20DDFAD02EE8CBA1173CA8F2D0FCFA3BE14688740B314D90)，复制完整的跳转链接。 |  |
  | 标签类型 | 请选择“碰扫合一”类型。 |  |
  | 标签信息 | 标签预览 | 当您选中具体的应用链接名称后，标签信息会自动显示该应用的Logo。 |
  | 服务卡片信息 | Logo | 选择作为卡片Logo的图片。 图片为JPG/JPEG/PNG格式，小于100KB，长宽比1:1（推荐尺寸为200*200）。 |
  | Banner | 选择作为卡片Banner的图片。 图片为JPG/JPEG/PNG格式，小于150KB，长宽比10:7（推荐尺寸为600*420）。 |  |
  | 标题 | 输入卡片标题，长度为0~6个字符。 |  |
  | 描述 | 输入卡片描述信息，长度为0~12个字符。 |  |
  | 按钮文字 | 输入卡片按钮上的文字，长度为0~4个字符。 |  |
5. 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
  若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/ICyRqXwzTrq7hWYoFyqo-A/zh-cn_image_0000002748609473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=C46CEE83A82695247FAC06439406E8057C297D721318FB7B100818BA7D87AC7F)

#### 创建元服务标签

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 选择目标元服务后，左侧导航栏选择“基础服务 > 近场服务 > 标签服务”。
3. 在标签服务主界面，点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/SzWp1DdtTQKV1_Lau1EVxw/zh-cn_image_0000002748609475.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=95FE537EA954B6BD5DC7897CCD345A2E57217A141C04081223B1B8B702B9CF0F)
4. 进入“新建标签”页面，选择“碰扫合一”标签类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/PLIkK8usSJiwZeALVWnaXw/zh-cn_image_0000002719089498.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F3BC6A2CD347FECC759CCD039B149316F2B8B15176D43036C0968B1CC3ED01D)
  | 模块 | 配置项 | 填写说明 |
  | --- | --- | --- |
  | 基本信息 | 标签名称 | 填写元服务标签的名称，长度为0~128个字符。 |
  | 选择链接名称 | 您可以选择在App Linking中已生效且关联本元服务的元服务链接。如果链接数量较多，您可以输入关键词进行模糊筛选。如果您还没有成功发布元服务链接，可点击页面的“去创建”跳转至“基础服务 > 元服务链接”页面，[创建元服务链接](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section48651523147)。 |  |
  | 自定义参数 | 当您选中具体的元服务链接名称后，系统会自动显示您在创建元服务链接时[设置的自定义参数](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section125451919568)。 以key=value的键值对形式展示，多个键值对之间以“&”分隔。 例如：key1=value1&key2=value2&key3=value3 |  |
  | 跳转链接预览 | 您可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/4t8I0IftTGOIJAvs-zK-dQ/zh-cn_image_0000002748609471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7F96719765E6AE8BDBFF47224E1B7E9D42EF32F2D903EA8D69F4C34408A5626)，复制跳转链接。新增元服务标签成功后，元服务链接的有效期将变更为长期有效。 |  |
  | 标签类型 | 请选择“碰扫合一”类型。 |  |
  | 标签信息 | 标签预览 | 当您选中具体的元服务链接名称后，标签信息会自动显示该元服务的Logo。 |
  | 服务卡片信息 | Logo | 选择作为卡片Logo的图片。 图片为JPG/JPEG/PNG格式，小于100KB，长宽比1:1（推荐尺寸为200*200）。 |
  | Banner | 选择作为卡片Banner的图片。 图片为JPG/JPEG/PNG格式，小于150KB，长宽比10:7（推荐尺寸为600*420）。 |  |
  | 标题 | 输入卡片标题，长度为0~6个字符。 |  |
  | 描述 | 输入卡片描述信息，长度为0~12个字符。 |  |
  | 按钮文字 | 输入卡片按钮上的文字，长度为0~4个字符。 |  |
5. 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
  若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/tEfOcCBASPaErCPQyDBJbA/zh-cn_image_0000002718929568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C5C493FC2393892FFBE83DA647F84ACBA4136A3D345CFA114AEBE491F8DA2EC)
