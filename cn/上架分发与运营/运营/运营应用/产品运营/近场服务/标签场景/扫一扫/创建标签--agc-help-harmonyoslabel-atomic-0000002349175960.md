---
title: "创建标签"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-atomic-0000002349175960
fileName: agc-help-harmonyoslabel-atomic-0000002349175960
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 标签场景 > 扫一扫"
updated: "2026-10-09 13:46:28"
---
# 创建标签

#### 前提条件

1. 您已开通近场服务权限。
2. 您的应用/元服务已成功创建应用链接/创建元服务链接。

#### 创建应用标签

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 选择目标应用后，左侧导航栏选择“推广运营 > 增长运营 > 近场服务 > 标签服务”。
3. 在标签服务主界面，点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/hWR34PfzRIuyXF1buT9Xvw/zh-cn_image_0000002748529439.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E7AA282FEA3BF28F398F06F58A6D564F7C765C8D4DEF639A3D5818D5B0E8274)
4. 进入“新建标签”页面，选择“扫一扫”标签类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/UOBLuWw7QYykni2tSCmSBw/zh-cn_image_0000002748529449.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=71D415DB33FD859ECCB319EAD150FF35DA112BEC8C0A7FC59E33825CF72CC69A)
  | 模块 | 配置项 | 填写说明 |
  | --- | --- | --- |
  | 基本信息 | 标签名称 | 填写应用标签的名称，长度为0~128个字符。 |
  | 选择链接名称 | 您可以选择在App Linking中已成功发布且关联本应用的应用链接。如果链接数量较多，您可以输入关键词进行模糊筛选。如果您还没有成功发布应用链接，可点击页面的“去创建”跳转至“App Linking > 应用链接”页面，[创建应用链接](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp#在agc为应用创建关联的网址域名)。 |  |
  | 域名 | 当您选中具体的应用链接名称后，系统会自动显示该链接的域名。 |  |
  | 服务路径 | 如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义域名路径，长度为0~256个字符。 例如：/path1/path2/path3 |  |
  | 自定义参数 | 如果您需要实现碰一碰该标签，打开应用内指定页面，可以在此输入自定义参数，长度为0~256个字符。 需要按key=value的键值对形式输入，多个键值对之间以“&”分隔。 例如：key1=value1&key2=value2&key3=value3 |  |
  | 跳转链接预览 | 当您录入域名、服务路径、自定义参数时，系统会实时拼接完整的跳转链接，服务路径与自定义参数间以“?”相连。您可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/wA2HLlOqRxeMkJwYkULHlw/zh-cn_image_0000002748529445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C97AF673816738D21AC13F65E24126548C0905F46300D4A7B75387C2D33D00C)，复制完整的跳转链接。 |  |
  | 标签类型 | 请选择“扫一扫”类型。 |  |
  | 标签信息 | 标签预览 | 当您选中具体的应用链接名称后，标签信息会自动显示该应用的Logo。 |
5. 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
  若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/nJ72fQ5jQ8GM9WXzOkcJSg/zh-cn_image_0000002748609513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=40404B46A98589050CEDCE06380258E0AEBCD23A8ECC0CB996A9C2196F411240)

#### 创建元服务标签

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 选择目标元服务后，左侧导航栏选择“基础服务 > 近场服务 > 标签服务”。
3. 在标签服务主界面，点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/RFCeFQEsR3W-FlPmdnolWQ/zh-cn_image_0000002735779558.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE8B3B3DBD075078FF9342A3CCD5E7984269C5971F96AFEBC28BD187816DABB8)
4. 进入“新建标签”页面，选择“扫一扫”标签类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/QH8-97bGQFyVRdkbiYBv-Q/zh-cn_image_0000002718929614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCC1EF0D406DEA7AA59CE2DDCB32AF6A1544AEED450C9EA5994610750B122B11)
  | 模块 | 配置项 | 填写说明 |
  | --- | --- | --- |
  | 基本信息 | 标签名称 | 填写元服务标签的名称，长度为0~128个字符。 |
  | 选择链接名称 | 您可以选择在App Linking中已生效且关联本元服务的元服务链接。如果链接数量较多，您可以输入关键词进行模糊筛选。如果您还没有成功发布元服务链接，可点击页面的“去创建”跳转至“基础服务 > 元服务链接”页面，[创建元服务链接](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section48651523147)。 |  |
  | 自定义参数 | 当您选中具体的元服务链接名称后，系统会自动显示您在创建元服务链接时[设置的自定义参数](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-applinking#section125451919568)。 以key=value的键值对形式展示，多个键值对之间以“&”分隔。 例如：key1=value1&key2=value2&key3=value3 |  |
  | 跳转链接预览 | 您可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/iNFc9pq-TWiv5PnCOD7hEQ/zh-cn_image_0000002718929622.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F3A103C1E8BA462E6C47E890F707B8A4FD87CFF757FC24B2D6614280906B1CD)，复制跳转链接。新增元服务标签成功后，元服务链接的有效期将变更为长期有效。 |  |
  | 标签类型 | 请选择“扫一扫”类型。 |  |
  | 标签信息 | 标签预览 | 当您选中具体的元服务链接名称后，标签信息会自动显示该元服务的Logo。 |
5. 配置完成后，点击页面顶部的“提交”后等待审核。可在标签服务列表中查看已创建的标签状态。
  若审核通过，标签状态会由“审核中”变更为“已生效”；若审核未通过，标签状态会由“审核中”变更为“驳回”，请检查服务卡片配置是否完整、有效，重新点击“提交”等待审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/MzM46ZZXQu2FcOyovW3PjQ/zh-cn_image_0000002718929616.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=60926F40688FA619C62F8F75FB677050064AC04AC9A4F2AE413881FA5E339E76)
