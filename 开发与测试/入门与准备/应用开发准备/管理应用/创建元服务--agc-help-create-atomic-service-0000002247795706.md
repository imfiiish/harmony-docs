---
title: "创建元服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-atomic-service-0000002247795706
fileName: agc-help-create-atomic-service-0000002247795706
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理应用"
updated: "2026-10-09 13:44:40"
---
# 创建元服务

APP ID是应用开发与发布的关键要素，是识别应用的唯一标识。如需在华为应用市场发布元服务，或者使用HarmonyOS 开发者中心提供的各类服务，首先要在HarmonyOS 开发者中心为您的软件包创建对应的元服务，从而为元服务生成一个唯一的APP ID。

每个软件包需要创建一个元服务。如需将一个软件包分发至多个设备类型，可在配置支持设备时勾选多个设备类型，无需创建多个元服务。

#### 前提条件

您已[注册华为开发者账号并实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-verification-0000002722787594)。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID列表”页签。
3. 左上角下拉选择“HarmonyOS”，再点击右上角“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/g1ts02oFTsOuTo0zJfG-pw/zh-cn_image_0000002723225344.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2B59DCC6E5B17BA1CCB6CC8826FD7580E76E8235C7D34640CB8AF3205041BE0)
4. 在打开的“新建APP ID”页面，填写元服务基础信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Aut3r2AXSQKPziUFgJo3xg/zh-cn_image_0000002723219008.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=88BC9FED600F6331D332BB0686AD703FB7DAC2D789EA904A97F92399B0FDDBC6)
  | 参数 | 说明 |
  | --- | --- |
  | 应用类型 | 选择“元服务”。 |
  | 应用名称 | 元服务在华为应用市场详情页展示的名称。 元服务名称中不能含有“黄赌毒”等低俗敏感字样，且不能与其他开发者的在架HarmonyOS NEXT应用/元服务相同。 说明： 应用名称属于知识产权范畴，重名可能导致侵权纠纷，给您带来不必要的法律风险。请选择独特且具有辨识度的名称，既能体现应用的特色，又能避免侵权风险。如提示名称已被占用，请更换新的名称。如果发现有人侵权盗版，可通过[互动中心](https://developer.huawei.com/consumer/cn/message-center/myMessage)提起申诉。 |
  | 应用分类 | 说明： 应用分类设置后不支持修改，请谨慎选择。 元服务暂不支持游戏，仅支持选择“应用”。 |
  | 支持设备 | 选择元服务可分发的设备类型。 支持设备中的“手表”指代运动手表和/或智能手表。若勾选“手表”，元服务创建完成后，应用详情和应用信息页面“支持设备”栏将默认勾选智能手表，您可继续添加或切换成运动手表，详见[配置支持设备](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-devicetype-0000002293811138)。请根据您软件包里声明的设备（即module.json5配置文件中[“deviceTypes”标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#devicetypes标签)的枚举值）勾选对应的支持设备，确保软件包里声明的设备范围大于等于此处勾选的支持设备范围。 在元服务提交上架前，您可随时[在应用信息页面修改支持设备](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-devicetype-0000002293811138)，支持由单设备改为多设备，或多设备改为单设备。但是元服务一旦发布，升级版本只支持增加设备，无法删除已选择的设备。 |
  | 默认语言 | 华为应用市场客户端应用详情页中应用相关描述的默认语言，请您根据实际情况选择。 如果该应用没有提供本地化语言的应用信息，则应用信息将以默认语言显示。 |
  | 应用所属项目 | 为元服务选择所属的项目。如需将元服务添加到已有项目，点击下拉框进行选择。如需将元服务添加到新项目，直接在框中填写新项目名称。 |
5. 点击“确认”，元服务APP ID创建成功，进入应用详情页。
  - 您可参考页面向导，继续执行后续操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/o1zl6vFGSjKZCmwGLg-waA/zh-cn_image_0000002723059100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=E54EC5F4A51272CB3144656768FC85ED9BB176D52F3A90672364F5386932A867)
  - 您可以在此查看元服务的APP ID等详细信息，或者修改元服务的名称、支持设备、默认语言等。如果您的元服务需要集成的华为开放能力（如华为账号服务）依赖公钥指纹，您还需要在元服务调试或上架前配置公钥指纹。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/mmiKbXjdTw2K6hnrsFW7ow/zh-cn_image_0000002752698881.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=595562F846F7F39E0607A86A8D3A8482C8C2860EB09387317D5FC9C46EEE9D10)
6. 返回APP ID列表，创建的元服务会展示在列表中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/RVSvyd1FT3StFV0ExXCLkg/zh-cn_image_0000002723065424.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AD02A81D241BF7AF3607E0282C9C92AA38859D18B7B56A1075F18C143E84445)
