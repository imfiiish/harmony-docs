---
title: "创建小游戏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-minigame-0000002434138360
fileName: agc-help-create-minigame-0000002434138360
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理应用"
updated: "2026-10-09 13:44:42"
---
# 创建小游戏

APP ID是应用开发与发布的关键要素，是识别应用的唯一标识。如需在华为应用市场发布小游戏，或者使用HarmonyOS 开发者中心提供的各类服务，首先要创建小游戏，从而为小游戏生成一个独一无二的APP ID。

#### 前提条件

您已[注册华为开发者账号](https://developer.huawei.com/consumer/cn/doc/start/registration-and-verification-0000001053628148)并[实名认证](https://developer.huawei.com/consumer/cn/doc/start/itrna-0000001076878172)。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入开发者管理页面。
2. 在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“HarmonyOS”，再点击右上角“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/WPeLuag8TraJ2UIc2DG3dw/zh-cn_image_0000002723832184.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF3929E7A63A646664C0904E58319555D3691701C3DA7C71A99920BBFB2AB245)
3. 进入“新建APP ID”页面，填写小游戏信息，完成后点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/9D6si_mXSdSf1vQo0TnPug/zh-cn_image_0000002753431947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFE24798CE998E7476023AA73B9FB1C21A67C920AD4A221E0E758D2931BE03BA)
  | 参数 | 说明 |
  | --- | --- |
  | 应用类型 | 选择“元服务”。 |
  | 应用名称 | 小游戏在华为应用市场详情页展示的名称。 名称中不能含有“黄赌毒”等低俗敏感字样，且不能与其他开发者的在架HarmonyOS NEXT应用/元服务/小游戏相同。如提示名称已被占用，请更换新的名称。如果发现有人侵权盗版，可通过[互动中心](https://developer.huawei.com/consumer/cn/message-center/myMessage)提起申诉。 关于小游戏名称的更多要求，请参考[元服务信息审核规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50129)。 |
  | 应用分类 | 选择“小游戏”。 说明： 应用分类设置后不支持修改，请谨慎选择。 |
  | 支持设备 | 选择小游戏发布后运行的设备，默认选择手机。 说明： 小游戏只支持手机、平板和PC/2in1设备。 请根据您软件包里声明的设备（即module.json5配置文件中[“deviceTypes”标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#devicetypes标签)的枚举值）勾选对应的支持设备，确保软件包里声明的设备范围大于等于HarmonyOS 开发者中心上勾选的支持设备范围。 在小游戏发布前，您都可以在应用信息页面修改支持设备，支持由单设备改为多设备，或多设备改为单设备。但是小游戏一旦发布，升级时仅允许增加设备类型，不支持删除原有在架小游戏已选择的设备类型。例如，在架小游戏支持的设备类型为“手机”，升级应用时您无法取消勾选“手机”选项。 |
  | 默认语言 | 华为应用市场客户端应用详情页中应用相关描述的默认语言，请您根据实际情况选择。如果该应用没有提供本地化语言的应用信息，则应用信息将以默认语言显示。 |
  | 应用所属项目 | 为小游戏选择所属的项目。 如需将小游戏添加到已有项目，点击下拉框进行选择。 如需将小游戏添加到新项目，直接在框中填写新项目名称。 |
4. 小游戏APP ID创建成功后进入应用详情页。
  - 您可参考页面向导，继续执行后续操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/wnn3cDcnQxys0Uu1Hg8B0Q/zh-cn_image_0000002723673542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=8887273A9A19DF8FA35AE34A7F0A9761D4FD7831F3FCBC3DB5EF76A14C500193)
  - 您可以在此查看小游戏的APP ID等详细信息，或者修改小游戏的名称、支持设备、默认语言等。小游戏创建成功后，HarmonyOS 开发者中心会为您自动生成包名，格式为“com.atomicservice.[appid]”，不支持手动修改。
    - 小游戏必须申请“存储空间管理”服务，若未申请该服务会导致小游戏运行出现问题，申请方式请参见存储空间管理服务。如需使用其他华为开放能力，具体操作请参考管理接入的华为开放能力。
    - 小游戏必须申请JSVM权限，若未申请该权限会导致小游戏运行出现问题，申请方式请参见申请JSVM权限。如需使用其他ACL权限，具体操作请参考管理ACL权限。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/1cKhkx0eS-W3tGfw-CaIpw/zh-cn_image_0000002753273317.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D52BA8A1138FB4EA18E878AAF58BFAC0C46A5FE2CB46910D94AD12BA718EE1E)
5. 返回APP ID列表，创建的小游戏会展示在列表中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/rAF4v9pUTU-pNruXR2czhQ/zh-cn_image_0000002753433225.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=8608F87E43AE6FF1D5B84B0804D44933C5AE6E83451187F1998506A39F3DD09E)
