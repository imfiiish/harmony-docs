---
title: "回退版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-rollback-0000002629889472
fileName: game-center-rollback-0000002629889472
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏维护"
updated: "2026-11-05 12:42:09"
---
# 回退版本

您可以将当前在架的应用版本回退到上一个版本。版本回退是将当前在架版本回退到最近一次上架的应用版本，且只能按照版本发布顺序依次回退。如果您已回退到初始版本，您将无法继续回退。

通过分阶段发布的应用版本暂不支持回退。

#### 前提条件

待回退版本前至少存在一个在架版本。例如：某应用按Version1->Version2演进，则可以从Version2回退至Version1，但无法对Version1进行回退。

#### 非多版本提交回退申请

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的应用。
3. 左侧导航栏选择“分发 > 应用上架 > 版本信息”，点击已在架的版本信息。
4. 点击右上角的“版本回退”，在弹出框中填写回退原因，并点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/YutW2IZxTpyvOaB8WIbHTw/zh-cn_image_0000002764135442.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=77030E3694B628FB474858775BD8EE4FE2B9496A4638D6EC3B217D8C034604E5)
  此时版本信息页面显示该版本“已上架（回退申请中）”，为确保您回退版本符合当前华为应用市场的发布标准，华为方会对回退申请进行审核，请耐心等待审核通过即可。
  当您的应用从版本2回退到版本1后，如果您想再次对版本1升级，您需要确保您提交的应用签名与版本2的应用签名一致，否则选取软件包时会弹出错误提示框。相关内容请参见[软件包签名不一致如何处理](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-upgrade-version-0000002660208653#section17520173352618)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/Dck-WmvzQW6VeF-86bp2kA/zh-cn_image_0000002764135444.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=F54FE0283C23C0777E215A1AEADCB396EEE7D3B0E3D7A9B971CAC86475B8EE74)
