---
title: "创建活动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-setup-activities-app-create-0000002182557856
fileName: game-center-next-setup-activities-app-create-0000002182557856
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏运营 > 活动运营"
updated: "2026-10-14 08:50:20"
---
# 创建活动

游戏中心面向所有实名认证的联运应用及游戏开发者开放运营活动管理功能，您可自助创建运营活动，通过审核后即可在游戏中心正式上线，实现拉新、促活、创收等经营目标。

#### 活动目的

您可以基于不同的目的创建相应活动，活动管理当前提供以下5种活动目的场景供您选择。

| 活动目的场景 | 活动目的简介 |
| --- | --- |
| 预约有奖 | 创建活动提升预约量。 |
| 安装有奖 | 创建活动提升安装量。 |
| 登录有奖 | 创建活动增加用户登录。 |
| 提升付费 | 创建活动提升用户充值付费。 |
| 流失召回 | 创建活动召回流失用户。 |

#### 活动形式

基于不同的活动目的，您可以选择不同的活动形式。目前HarmonyOS应用支持以下三种的活动形式，您可按需选择。

- 直接发奖：用户达成特定操作，奖品直接发放到账。
- 签到活动：活动期间，用户签到指定天数，奖品直接发放到账。
- 无奖品H5：无需提供奖品，制作H5页面可用于宣传游戏内版本更新或游戏内活动。

#### 活动准备

- 已成功创建应用，且软件包类型为“APP（HarmonyOS应用）”，支持设备为“手机”。
- 提前准备活动落地页素材。
  | 准备项 | 说明 |
  | --- | --- |
  | 活动封面图片 | 要求宽高比为16:9，分辨率为1280*720px，且大小不超过200KB的JPG格式图片。 说明： 设计图无需Logo和文字，尽量突出活动主题和元素，更详细要求可参照[活动素材规范](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261014165020.18106554985004709326936499316473:50001231000000:2800:E66C68D0EAA9A2E20347552C2CEDB13415CE214B013900508D6862CCC534CA58.zip?needInitFileName=true)。 |

#### 配置活动奖品

若创建无奖品活动可跳过该步骤。

通过各类运营活动，为用户提供活动奖励，以直接发奖形式向用户发放奖品，需先配置可添加至运营活动的活动奖品，配置活动奖品操作步骤如下。文中具体参数说明请参见[参数说明](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-setup-activities-app-param-0000002217355041)。

1. 登录HarmonyOS 开发者中心，选择“应用管理 > 推广运营 > 活动运营 > 奖品管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/uon2F9ExQ9KZ-QZfirhpGw/zh-cn_image_0000002725076584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=D57EAC2671491D707F04D0702BDBA45A6E9F264EDCF00B4721E1B7B4EF7E2C2C)，在弹出的筛选弹窗中选择需要新增奖品的应用。
2. 新增奖品。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/6hzB6MFETeKvPnX_8pt82A/zh-cn_image_0000002762547448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D0AA0F2E6073C1FB6491317C3CC1873AB7C860F94B38E96845C78A8200927AA)
3. 填写奖品信息，完成后点击右上角“提交”提交审核。

#### 创建活动

配置活动奖品并提交审核后，您可按如下步骤创建活动。文中具体参数说明请参见[参数说明](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-setup-activities-app-param-0000002217355041)。

1. 登录HarmonyOS 开发者中心，选择“应用管理 > 推广运营 > 活动运营 > 活动管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/iKzNldakS1yiCoQDs505GA/zh-cn_image_0000002754525585.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F4AF829E432C169AA58614E522F5903218D1C7367D482B63FEF27B71CFE0CF5)，在弹出的筛选弹窗中选择需要新增奖品的应用。
2. 新建活动。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/TU7zxr8zTj-BAHewCQ6pdQ/zh-cn_image_0000002791897377.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B77118E627F81411FD63572BD707C89F03D9EB033E06577DC40555E2760A4C8)
3. 配置活动规则。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/cRXkD0OBQuiM0NkxQN69ew/zh-cn_image_0000002762542004.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=199839CE20BD4363C9DEA094727BBB8060B812647D49AA431A6CA58F91F769EA)
4. 下滑页面至“活动奖品配置”区域配置活动奖品（若“活动形式”选择“无奖品H5”无需配置，不展示该内容）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/s8Un24ivT42k0rN4CdgLyg/zh-cn_image_0000002724632274.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=944FFDC0EC77F458CE69E344FF451B808E64FD37AAC2F118393F756C1468C657)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/c9Z2WjYkShSLRrFNyPLrsQ/zh-cn_image_0000002754231937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=04D96952A4463F7145D332FFF012543877C60FF6D7E2CCBF0ACDA6136D71BE41)
5. 配置活动落地页及其它信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/LaM_qdT_Q3yxJdNL2XtRcw/zh-cn_image_0000002754621307.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB47DAA675E3FEB97C906FF6BBF85E6E96432A018492F98228C34A10A5E649CF)
6. 审核与上架。
  点击页面右上角“提交审核”提交审核后，华为工作人员审核活动申请预计需要1~3个工作日，请耐心等待。审核结果可在状态栏查看。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/lZnfx52ARU-g1THqeHuQPg/zh-cn_image_0000002218220921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CF6710AFC5F88F13673A0198E846DBC731C1D9D2160BC5D9B1E95962216E70D)
  若想修改审核中的活动，请先撤销运营活动的申请，重新编辑活动后再提交审核。
