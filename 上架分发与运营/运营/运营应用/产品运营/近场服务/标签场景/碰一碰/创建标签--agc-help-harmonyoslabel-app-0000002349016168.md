---
title: "创建标签"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-app-0000002349016168
fileName: agc-help-harmonyoslabel-app-0000002349016168
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 标签场景 > 碰一碰"
updated: "2026-10-09 13:46:30"
---
# 创建标签

#### 前提条件

1. 您已开通近场服务权限。
2. 您的应用/元服务已成功创建应用链接/创建元服务链接。

#### 创建应用标签

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 选择目标应用后，左侧导航栏选择“推广运营 > 增长运营 > 近场服务 > 标签服务”。
3. 在标签服务主界面，点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/zyKgyIZ7QReaWpGGpT1XZg/zh-cn_image_0000002748530091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=A70C3F744DBB7F967F7D13335A89EF83E33D936B9D0207A1D9938C5A8C6F4CCE)
4. 进入“新建标签”页面，选择“碰一碰”标签类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/YS5TOY3ISVqIZ2Ws2c5EkA/zh-cn_image_0000002718930276.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=A493D158BC9CBB4A27BE6D2C427B714395281CC5F9CC2271D607DBEB558F0F93)
  | 模块 | 配置项 | 填写说明 |
  | --- | --- | --- |
  | 基本信息 | 标签名称 | 填写应用标签的名称，长度为0~128个字符。 |
  | 选择链接名称 | 您可以选择在App Linking中已成功发布且关联本应用的应用链接。如果链接数量较多，您可以输入关键词进行模糊筛选。如果您还没有成功发布应用链接，可点击页面的“去创建”跳转至“App Linking > 应用链接”页面，[创建应用链接](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp#在agc为应用创建关联的网址域名)。 |  |
  | 域名 | 当您选中具体的应用链接名称后，系统会自动显示该链接的域名。 |  |
  | 服务路径 | 如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义域名路径，长度为0~256个字符。 例如：/path1/path2/path3 |  |
  | 自定义参数 | 如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义参数，长度为0~256个字符。 需要按key=value的键值对形式输入，多个键值对之间以“&”分隔。 例如：key1=value1&key2=value2&key3=value3 |  |
  | 跳转链接预览 | 当您录入域名、服务路径、自定义参数时，系统会实时拼接完整的跳转链接，服务路径与自定义参数间以“?”相连。您可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/GrRa_SyRT-yLJX7ucggsSQ/zh-cn_image_0000002748610175.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6E99A956930867F7BA773B5CD63A924FF12EB11BA905E891A8C05A5D02EB5B0)，复制完整的跳转链接。 |  |
  | 标签类型 | 请选择“碰一碰”类型。 |  |
  | 服务卡片信息 | Logo | 选择作为卡片Logo的图片。 图片为JPG/JPEG/PNG格式，小于100KB，长宽比1:1（推荐尺寸为200*200）。 |
  | Banner | 选择作为卡片Banner的图片。 图片为JPG/JPEG/PNG格式，小于150KB，长宽比10:7（推荐尺寸为600*420）。 |  |
  | 标题 | 输入卡片标题，长度为0~6个字符。 |  |
  | 描述 | 输入卡片描述信息，长度为0~12个字符。 |  |
  | 按钮文字 | 输入卡片按钮上的文字，长度为0~4个字符。 |  |
5. 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
  若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/CtV9_v34S8KNfOE8HqlHsQ/zh-cn_image_0000002748610169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=5657433D67F2623F8A61D6876B068F22B96106DEE10C38E7B7CC397186CA7AD5)

#### 创建元服务标签

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 选择目标元服务后，左侧导航栏选择“基础服务 > 近场服务 > 标签服务”。
3. 在标签服务主界面，点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/hZimviUaS1CZWuUcxh-a2g/zh-cn_image_0000002718930270.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=A35615B578B161286E628B564069EF131BDAC009C4CA12DA46A33E5B02853F2C)
4. 进入“新建标签”页面，选择“碰一碰”标签类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/tH0SUo0yTJODrTWjEa97LA/zh-cn_image_0000002719090190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E40F0B751F1D0CFFC27B0BA7648F9107A5C03C28727AD1F465962FF0A79D99B)
  | 模块 | 配置项 | 填写说明 |
  | --- | --- | --- |
  | 基本信息 | 标签名称 | 填写元服务标签的名称，长度为0~128个字符。 |
  | 选择链接名称 | 您可以选择在App Linking中已生效且关联本元服务的元服务链接。如果链接数量较多，您可以输入关键词进行模糊筛选。如果您还没有成功发布元服务链接，可点击页面的“去创建”跳转至“基础服务 > 元服务链接”页面，[创建元服务链接](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section48651523147)。 |  |
  | 自定义参数 | 当您选中具体的元服务链接名称后，系统会自动显示您在创建元服务链接时[设置的自定义参数](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section125451919568)。 以key=value的键值对形式展示，多个键值对之间以“&”分隔。 例如：key1=value1&key2=value2&key3=value3 |  |
  | 跳转链接预览 | 您可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/fPmdXU0oR-GIcncQHRVwpA/zh-cn_image_0000002748530097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D52D73CD8EF381DE893E9CABF48F130B7D77ABC9A1197A4AA42B11450CAE237)，复制跳转链接。新增元服务标签成功后，元服务链接的有效期将变更为长期有效。 |  |
  | 标签类型 | 请选择“碰一碰”类型。 |  |
  | 服务卡片信息 | Logo | 选择作为卡片Logo的图片。 图片为JPG/JPEG/PNG格式，小于100KB，长宽比1:1（推荐尺寸为200*200）。 |
  | Banner | 选择作为卡片Banner的图片。 图片为JPG/JPEG/PNG格式，小于150KB，长宽比10:7（推荐尺寸为600*420）。 |  |
  | 标题 | 输入卡片标题，长度为0~6个字符。 |  |
  | 描述 | 输入卡片描述信息，长度为0~12个字符。 |  |
  | 按钮文字 | 输入卡片按钮上的文字，长度为0~4个字符。 |  |
5. 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
  若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/uy6ezlSzRGah4B9D-PAZKQ/zh-cn_image_0000002748530099.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=9529E89EE6D57B2E1231710FC668448E191571F6D0698180E9F1F66B107087A9)
