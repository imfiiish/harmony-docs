---
title: "更新应用信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-update-0000002271413697
fileName: agc-help-maintain-update-0000002271413697
lang: cn
section: "上架分发与运营 > 上架 > 维护应用"
updated: "2026-10-09 13:45:38"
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/W0JXbTxqQCeZjRMnyMU6RQ/zh-cn_image_0000002757046397.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ADC855066D4868AD4DB335271DC62A94674811347D7BC54E14FE38024558063)

1. 点击左侧导航栏“应用信息”，更新应用详情，完成后点击“下一步”，系统进入“新版本 - 准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/g7A1wdMuSsm1kqucVFcE7Q/zh-cn_image_0000002757129755.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=E48245D2A7E6AD4C62B303B10B2C7E23818FD792CE71FBAC910C9D9912FF5A55)

1. 在右侧“软件版本”下点击“去选择”，直接选择当前在架软件包，点击“确认选取”。
  此处务必选择在架软件包，如果选择上传与在架不同的软件包，即使versionCode没有变化也不支持同版本升级，必须[升级应用版本](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-upgrade-0000002236494386#section166011045192419)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/mvgm102WQTmHtmor_vnyfQ/zh-cn_image_0000002727689428.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=74D68019C0F541F0AFDAFE33FE0BB185C483FC30AD07F284CDCF223CDD9775F7)

1. （可选）设置软件包是否加密。
  对于非付费应用，您可以结合实际情况选择是否对分发的软件包进行加密。
  - 加密：用户在客户端安装的软件包为加密的，安全性较高。
  - 不加密：用户在客户端安装的软件包为不加密的，应用的启动速率较快。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/9OCBQap9Tdaoef720EPKqA/zh-cn_image_0000002727692138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F2FFE8586336E3F94A42BA6F6F2B307402DB977B5896CF398C8589E63EBEC67)
2. 更新发布国家或地区、可本地化基础信息（应用介绍、一句话简介、新版本特性、素材）、付费情况等其它应用版本信息，具体请参见发布应用。
3. 应用版本信息更新完成后，点击右上角“提交审核”，根据需要选择是否进行智能预检。系统提示当前版本提交软件包versionCode与在架版本versionCode相同，点击“确认提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/JLH5usOKTTmVkjFYaOj2yg/zh-cn_image_0000002727695102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=A03638DC48F9E13DFB317B1A661B41239D2CDD5D93A27827B9FF3BF70955216D)
4. 提交成功后，应用状态更新为“正在等待审核”，版本号不变。审核通过后，应用详情更新成功，用户在华为应用市场将看到最新的应用详情信息。
