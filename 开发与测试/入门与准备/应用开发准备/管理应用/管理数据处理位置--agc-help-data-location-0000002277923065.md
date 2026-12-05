---
title: "管理数据处理位置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-data-location-0000002277923065
fileName: agc-help-data-location-0000002277923065
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理应用"
updated: "2026-10-09 13:44:44"
---
# 管理数据处理位置

#### 简介

HarmonyOS 开发者中心的部分服务在处理您的应用及用户的数据时，需要您指定数据处理位置，以便这些服务能够在您期望的位置上处理您的应用及用户的数据。

如果您在使用这些服务时未指定数据处理位置，这些服务将在您为项目设置的默认数据处理位置处理您的应用及用户的数据。

需要您指定数据处理位置的服务及其相关策略如下：

| 服务名称 | 应用是否可访问所有已启用的数据处理位置 | 应用是否仅能访问默认数据处理位置 | 取消已启用的数据处理位置时是否自动清理云侧数据 | 修改默认数据处理位置时是否自动清理云侧数据 |
| --- | --- | --- | --- | --- |
| 认证服务 | √ | - | - | - |
| 云函数 | √ | - | - | - |
| 云数据库 | √ | - | - | - |
| 云存储 | √ | - | - | - |
| 云托管 | - | √ | - | √ |
| App Linking | √ | - | 动态链接配置数据以及其他指标数据不会被清理。 | 动态链接配置数据以及其他指标数据不会被清理。 |

如上表所示，部分服务在**修改默认数据处理位置**或**取消已启用的数据处理位置**时会自动清理云侧数据且无法找回。因此，请谨慎设置数据处理位置，尽量避免修改默认数据处理位置和取消已启用的数据处理位置等操作。如果涉及此类操作，请务必提前自行做好相关备份，充分评估由此产生的后果。

#### 数据处理位置的分布

HarmonyOS 开发者中心在全球范围内提供了四个数据处理位置供您选择：

- 中国
- 德国
- 俄罗斯
- 新加坡

#### 如何选择数据处理位置

在指定数据处理位置时（包括设置项目的默认数据处理位置），您需要考虑以下因素：

- 有关法律和政策的遵从。包括但不限于您的用户所在区域或国家的相关法律法规，以及联合国、中国、美国和其他国家的出口和制裁法律法规。
- 您的用户与数据处理位置的距离。距离的远近会影响网络时延。

#### 设置数据处理位置

您可以在以下两个场景设置项目的数据处理位置：

场景一：

在“开发者管理 > ID、证书和Profile > APP ID > 项目管理”页面设置数据处理位置。您可以设置一个或多个数据处理位置，设置步骤如下：

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，点击“项目管理”页签。
3. 在页面顶部的“项目”下拉框中选择您的项目，然后在“数据处理位置及策略”区域点击“数据处理位置”后的“启用”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/1A1noooQRuKUqEgXCenUVw/zh-cn_image_0000002728992000.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E50EAD8644A91EB14477656AC7AB4AC1E16316017B8B29E904FF514591EE362)
4. 阅读上方提示信息后，在“启用”栏为您的项目勾选一个或多个数据处理位置，并在“设为默认”栏将其中一个设置为默认数据处理位置。
  - 仅支持将已启用的数据处理位置设置为默认数据处理位置。
  - 当您只启用一处数据处理位置时，您必须将其设置为默认数据处理位置。
  - 当您设置多个数据处理位置后，您即可在多个位置处理您的应用及用户的数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/hV_wZ52XR92MaJYq4hRKaw/zh-cn_image_0000002728832152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C227764269F99AE4A440C8D2F213921A66408CAA926B8251D211DC498B647A0)
5. 设置完成后，点击“保存”。

场景二：

在首次开通服务时设置数据处理位置。您可以设置一个或多个数据处理位置，设置步骤如下（此处以开通云数据库服务为例）：

1. 在云数据库服务界面，点击“立即开通”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/n4cE_KaUR0OJ1e-x3Dlc4g/zh-cn_image_0000002758391771.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=5768FC2F4ECB938E20E1F2D29DE3E5FE71F974B28149A7C055B43BE302848EA5)
2. 仔细阅读弹出提示框的文字说明后，在“启用”栏为您的项目勾选一个或多个数据处理位置，并在“设为默认”栏将其中一个设置为默认数据处理位置。
  - 仅支持将已启用的数据处理位置设置为默认数据处理位置。
  - 当您只启用一处数据处理位置时，您必须将其设置为默认数据处理位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/2PbF5foUS1WkqJA7krskvw/zh-cn_image_0000002719090328.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E7EDC54D2D77687A3433FBE58B44441690DDE58BB5C4678F5B33EF00C91995F)
3. 设置完成后，点击“确定”。

#### 管理数据处理位置

如果您想要启用新的数据处理位置、取消已启用的数据处理位置，或是修改默认数据处理位置，您可参考以下步骤：

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，点击“项目管理”页签。
3. 在页面顶部的“项目”下拉框中选择您的项目，然后在“数据处理位置及策略”区域点击“数据处理位置”后的“管理”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/UqFzS_BUR26sA288NupylQ/zh-cn_image_0000002758511677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=C61FFFACE5662DB6402BB0DDAFF2E978EB4042F853EED5136698E265F2F8ACBF)
4. 在“数据处理位置”页面，您可：
  - 启用新数据处理位置：在想要启用的数据处理位置对应的“启用”栏进行勾选，完成后点击“确定”。
  - 取消已启用的数据处理位置：在想要取消启用的数据处理位置的对应“启用”栏去勾选，完成后点击“确定”。在确认弹窗中，阅读提示信息，确认并勾选操作提示项，点击“同意并继续”。若放弃修改，点击“取消”。
    - 默认数据处理位置不支持直接取消启用，如果您想取消该数据处理位置，您必须先修改默认数据处理位置。
    - 取消已启用的数据处理位置后，该数据处理位置上的部分服务的数据将被清除且无法恢复，该项目下各应用将无法访问该数据处理位置上的相关服务。相关服务的数据清理策略请参考文中对照表。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/2BKuOdUsRDmcSeSFMi_bSg/zh-cn_image_0000002718930418.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=089F8EBBA94A74CDD13EC687E2EE6E0ABF7CA88B02689EE6878A61155F3071E2)
  - 修改默认数据处理位置：在“设为默认”栏勾选新的默认数据处理位置，完成后点击“确定”。
    - 在“是否设为默认”栏勾选新的默认数据处理位置前，请先启用该数据处理位置。
    - 默认数据处理位置修改时间间隔不得低于1小时。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/M3PdXmqOQO6J0M0dguKDNQ/zh-cn_image_0000002728992004.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=155C0DFBA64AE0F294F6C0A7D445C5483B597EB2128FFEF89A444EF2CC79983E)

1. （可选）如果您修改了默认数据处理处理位置，界面会弹出提示框。请阅读弹框内容，确认并勾选操作提示项，点击“同意并继续”。若放弃修改，点击“取消”。
  修改默认数据处理位置后：
  - 如果您的服务只在默认数据处理位置上提供服务，则修改默认数据处理位置后原有的HarmonyOS 开发者中心云侧数据将被清除且无法恢复。
  - 项目下各应用的已发布版本将可能无法访问数据处理位置相关服务。
  - 修改默认数据处理位置后，仅在默认数据处理位置上提供服务的相关服务需要您重新开通。支持多数据处理位置的服务修改默认数据处理位置时，不需要重新开通服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/6q8OCgEMRsG0176sstAsnw/zh-cn_image_0000002718930406.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDD3D7891D28B55FB0EC0D8493255C8A73C374359C2327B22EDD9A29CDEDBB93)

#### 查看已设置的数据处理位置

设置完项目的数据处理位置后，您可以在“ID、证书和Profile > APP ID > 项目管理”页面的“数据处理位置及策略”区域查看已设置的数据处理位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/yzb9FQmARNSgS7ID4EuMMQ/zh-cn_image_0000002728832154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F730D90F9A2EBEA1CB2FA7397BA1944D889AA6DAA7F19A9C72C1584E9F674E2)

#### 管理数据处理位置策略

HarmonyOS 开发者中心的不同服务提供了不同的数据处理位置策略，当前HarmonyOS 开发者中心提供三种数据处理位置策略：

- “由您主动管理并指定数据处理位置”策略：适用于支持多数据处理位置的服务，即您的应用可访问所有已启用的数据处理位置。
- “由服务根据用户的活动区域自动匹配数据处理位置”策略：适用于支持多数据处理位置的服务，即您的应用可访问的数据处理位置由服务根据用户的活动区域自动匹配。
- “应用仅访问由您设置的默认数据处理位置”策略：适用于支持单数据处理位置的服务，即您的应用仅能访问默认数据处理位置。

您可以在“ID、证书和Profile > APP ID > 项目管理”页面的“数据处理位置及策略”区域查看您所开通服务的对应数据处理位置策略，如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/_GkgUJ0QR9mJ7pbFAm_dOw/zh-cn_image_0000002758511265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=0682A1D24881D1858B8C21286BEB15D237802E472AA0D8AA303934DBD620A0A0)
