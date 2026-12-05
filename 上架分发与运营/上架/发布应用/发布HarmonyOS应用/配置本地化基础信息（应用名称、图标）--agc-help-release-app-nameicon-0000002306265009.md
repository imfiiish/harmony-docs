---
title: "配置本地化基础信息（应用名称、图标）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-nameicon-0000002306265009
fileName: agc-help-release-app-nameicon-0000002306265009
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布HarmonyOS应用"
updated: "2026-10-13 02:06:24"
---
# 配置本地化基础信息（应用名称、图标）

您可以添加应用支持的语言，并配置对应语言的本地化信息。

例如，当您设置简体中文为默认语言，并且只配置中文的本地化信息，那么应用在所有设置的发布国家或地区的信息都将显示中文。如果您还设置了英文的本地化信息，那么语言设置为英文的用户就能看到英文的信息。在支持英文但不支持中文的国家或地区，也都会显示英文。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的应用。
3. 左侧导航选择“应用上架 > 应用信息”。
4. 进入“可本地化基础信息”区域，配置语言。
  默认展示创建应用时设置的默认语言，点击“管理语言列表”，在“语言选择”弹窗中勾选需要添加的语言。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/wZIe2KbRSQSVRFlREev2ug/zh-cn_image_0000002757039117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BC84E067DD095321348AE6E88946A4E39DDE4468472BA3824D5664466DC5644)
  当您配置多种语言后，您需要在“语言”下拉列表中依次选择配置的语言，为每种语言配置对应的应用名称和应用图标。如果您没有配置，则系统将使用默认语言配置的信息。
  - 当某语言的右侧显示绿色对勾图标，则表示该语言的本地化基础信息已填写并保存完毕。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/cRgMA-QLSaSRAbryBPveaw/zh-cn_image_0000002719090352.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=1080BAD193D396A6503B0D558E7303ACC5EABB60C4DF84361C97291BB39F3214)
  - 当还有语言对应的本地化信息尚未完善，则会有红色字体进行提示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/VWf-05XxTD-3to1crSCFbw/zh-cn_image_0000002748530259.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=45870266FE7A1945B71B3C5937574FCAEB3F4CBC9DA2EC8B9EE2685CE81FA05B)
5. 填写应用名称。
  应用名称默认为创建应用时设置的应用名称。若修改应用名称，应用名称必须满足如下条件：
  - 应用名称必须与软件包中的应用名称一致，且需符合应用信息审核规范。
  - 当您的应用发布地区包含中国大陆时，应用名称不能与本账号下、同一语言、同一设备类型的HarmonyOS应用的名称相同。
  - 当您的应用发布地区包含中国大陆时，应用名称不能与其他开发者名下的HarmonyOS应用/元服务的名称相同。
  应用名称属于知识产权范畴，重名可能导致侵权纠纷，给您带来不必要的法律风险。请选择独特且具有辨识度的名称，既能体现应用的特色，又能避免侵权风险。如果有提示应用名称被占用，请更换名称。如果发现名称被侵犯盗版，可通过[互动中心](https://developer.huawei.com/consumer/cn/message-center/myMessage)提起申诉。
6. 上传应用图标。若应用支持多种设备，需要选择不同设备的页签进行配置，以下截图仅为示例。应用图标必须与软件包中的应用图标一致，且需符合应用信息审核规范与素材规范。
  - 运动手表和智能手表共用一套素材，统一在“手表”页签上传。
  - 智慧屏设备素材请在“大屏”页签上传。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/sJjQyu_zR1WwtfiF-6LNDQ/zh-cn_image_0000002748610333.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA4A2ACDEDB3AD1B24D758C365BE2F36B2575A0089E16039348D1E51885E1853)
