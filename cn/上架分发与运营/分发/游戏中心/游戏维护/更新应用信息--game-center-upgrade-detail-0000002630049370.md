---
title: "更新应用信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-upgrade-detail-0000002630049370
fileName: game-center-upgrade-detail-0000002630049370
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏维护"
updated: "2026-11-05 12:42:08"
---
# 更新应用信息

若您想提升应用的下载转化率和市场曝光度，建议您时常更新在架应用详情。您无需更换软件包，通过升级同版本的方式即可更新应用的基本信息。升级审核通过后，应用详情更新成功。

若您的应用支持中、英等多个语种，更新应用图标/应用介绍截图/应用介绍内容时，请根据您的更新计划，先选择相应的语种，再对相应语种下的应用图标/应用介绍截图/应用介绍内容进行更新，否则会导致更新内容无法在您预期的语言模块下生效。

#### 前提条件

- 必须存在一个在架版本的应用。
- 更新在架应用详情需提前准备如下信息。
  - 兼容设备。
  - 可本地化基础信息：语言、应用名称、应用介绍、应用一句话简介、新版本特性、应用图标、应用截图和视频。
  - 应用分类。
  - 开发者服务信息：官网。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的下拉列表中选择待更新的应用，进入应用详情页。
3. 在“分发 > 应用上架 > 版本信息”页面的右上角点击“升级”，左侧导航栏新增“新版本 - 准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/B185uMFjTbSjra-Qr5jZCQ/zh-cn_image_0000002763976596.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6649336009200183FD22EF6AD78F174736FE7C0F1EC472F457D3D679463D5D4B)

1. 点击左侧导航栏“应用信息”，更新应用详情，完成后点击“下一步”，系统进入“新版本 - 准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/FaX0bE7HRsKw2x6AjkBz4Q/zh-cn_image_0000002793375127.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=F63C4F7FFC4C4C4307CFC711096F5D6B4CAC61703DB29410F75095249A1883CF)

1. 在右侧“软件版本”下点击“去选择”，直接选择当前在架软件包，点击“确认选取”。
  此处务必选择在架软件包，如果选择上传与在架不同的软件包，即使versionCode没有变化也不支持同版本升级，必须[升级应用版本](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-upgrade-version-0000002660208653#section166011045192419)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Atn1ECCKTQym7DH1eC9ASg/zh-cn_image_0000002793455341.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E77F6501ED16EB5226ED831C1E95BB8B2641678D95651080567C569FC7562A2D)

1. （可选）设置软件包是否加密。
  对于非付费应用，您可以结合实际情况选择是否对分发的软件包进行加密。
  - 加密：用户在客户端安装的软件包为加密的，安全性较高。
  - 不加密：用户在客户端安装的软件包为不加密的，应用的启动速率较快。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/MvRV-FR_T2ON8zENGGebHA/zh-cn_image_0000002764136502.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9DEC6631306F0A0449B29A87C8145DE06BE021653DD8084EF9A2F2939EDB672)
2. 更新发布国家或地区、可本地化基础信息（应用介绍、一句话简介、新版本特性、素材）、付费情况等其它应用版本信息，具体请参见发布HarmonyOS游戏。
3. 应用版本信息更新完成后，点击右上角“提交审核”，根据需要选择是否进行智能预检。系统提示当前版本提交软件包versionCode与在架版本versionCode相同，点击“确认提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/HHzuO33IRYW_hpDKostixg/zh-cn_image_0000002763976600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E75F891E24F21EBD03E112DB705E9D15AB8C889015F6AEE0344D44801AAEBBA1)
4. 提交成功后，应用状态更新为“正在等待审核”，版本号不变。审核通过后，应用详情更新成功，用户在华为应用市场将看到最新的应用详情信息。
