---
title: "配置本地化基础信息（应用名称、图标）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-nameicon-0000002327731069
fileName: agc-help-release-atomic-nameicon-0000002327731069
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布元服务"
updated: "2026-10-09 13:45:29"
---
# 配置本地化基础信息（应用名称、图标）

您可以添加元服务支持的语言，并配置对应语言的本地化信息。

例如，当您设置简体中文为默认语言，并且只配置中文的本地化信息，那么元服务在所有设置的发布国家或地区的信息都将显示中文。如果您还设置了英文的本地化信息，那么语言设置为英文的用户就能看到英文的信息。在支持英文但不支持中文的国家或地区，也都会显示英文。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的元服务。
3. 左侧导航选择“元服务上架 > 应用信息”。
4. 进入“可本地化基础信息”区域，配置语言。
  默认展示创建元服务时设置的默认语言，点击“管理语言列表”，在“语言选择”弹窗中勾选需要添加的语言。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/f3lB1uVjQHimj1k48G1Kxw/zh-cn_image_0000002727642000.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=37EFC8398DD3C71E54B8092F9B18D30A1A8470BF2DDDDB2BB21456A2CA62B1D9)
  当您配置多种语言后，您需要在“语言”下拉列表中依次选择配置的语言，为每种语言配置对应的应用名称和应用图标。如果您没有配置，则系统将使用默认语言配置的信息。
  - 当某语言的右侧显示绿色对勾图标，则表示该语言的本地化基础信息已填写并保存完毕。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/EY5pcKzJRQ2XuOJqbwt-Mw/zh-cn_image_0000002748609815.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=41DCB2B32DEA23B36AD4E10B27AE0B5451C23997D8150571B58A613C57779563)
  - 当还有语言对应的本地化信息尚未完善，则会有红色字体进行提示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/Hewki0fCTheuMVvlAmnlNA/zh-cn_image_0000002748609819.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=D70D076ADC3A1783FA5B9AAFD6CAB78B6CB7B463DD90EE55A32562BBD3CCB3E5)
5. 填写元服务名称。
  元服务名称默认为创建元服务时设置的应用名称。若修改元服务名称，元服务名称必须满足如下条件：
  - 元服务名称必须与软件包中的名称一致，且需符合元服务信息审核规范。
  - 元服务名称不能与本账号下、同一语言、同一设备类型的元服务的名称相同。
  - 元服务名称不能与其他开发者名下的HarmonyOS应用/元服务的名称相同。
  应用名称属于知识产权范畴，重名可能导致侵权纠纷，给您带来不必要的法律风险。请选择独特且具有辨识度的名称，既能体现应用的特色，又能避免侵权风险。如果有提示应用名称被占用，请更换名称。如果发现名称被侵犯盗版，可通过[互动中心](https://developer.huawei.com/consumer/cn/message-center/myMessage)提起申诉。
6. 上传元服务图标。若元服务支持多种设备，需要选择不同设备的页签进行配置，以下截图仅为示例。元服务图标必须与软件包中的图标一致，且需符合元服务信息审核规范与素材规范。
  - 运动手表和智能手表共用一套素材，统一在“手表”页签上传。
  - 智慧屏设备素材请在“大屏”页签上传。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/WERTgxc8T4C4sVAEGPmH9g/zh-cn_image_0000002718929922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=171029D0DC89E49FF0AF10BF7965D62BB814620286F7718F8BEA0EE0B0A4D455)
