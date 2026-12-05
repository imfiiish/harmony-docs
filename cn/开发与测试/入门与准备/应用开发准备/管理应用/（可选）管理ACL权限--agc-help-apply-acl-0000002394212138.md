---
title: "（可选）管理ACL权限"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-apply-acl-0000002394212138
fileName: agc-help-apply-acl-0000002394212138
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理应用"
updated: "2026-11-23 06:36:07"
---
# （可选）管理ACL权限

#### 概述

ACL权限即允许普通应用使用ACL方式跨级别申请的system_basic权限，又名受限开放权限。关于每个ACL权限的介绍、可用场景及其建议方案，请参考[受限开放权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/restricted-permissions)。

若应用/元服务确定使用ACL权限，请按如下流程操作：

**第一步：****[申请ACL权限](#section1845215191112)**

首先需在HarmonyOS 开发者中心申请ACL权限，HarmonyOS 开发者中心会根据应用/元服务的使用场景审核是否可以使用对应的权限。

**第二步：****[添加ACL权限至Profile文件中](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-profile-0000002270709473)**

审批通过、应用/元服务获取ACL权限后，您需创建用于签名的Profile文件，Profile文件将包含应用/元服务已获取的所有ACL权限。

**第三步：[在软件包配置文件中声明权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions)**

在软件包配置文件中添加权限信息。

在Profile中添加的权限必须包含软件包中声明的所有权限。如果应用/元服务使用的权限超出申请范围，或申请权限后使用的功能和场景超出可使用的范围，将影响应用/元服务调试或上架。

本文档介绍如何在HarmonyOS 开发者中心申请ACL权限。

#### 前提条件

- ACL权限仅允许在实现特殊场景与功能时使用。申请前，请先参考受限开放权限列表，确保应用/元服务的场景与功能满足申请ACL权限的条件。
- 目前海外仅支持亚太和欧洲地区申请ACL权限，其他区域暂不开放。

#### 申请ACL权限

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，点击“ACL权限”页签。
3. 在“选择应用”下拉框选择需申请ACL权限的应用/元服务，首先进入“我的申请”页面，若有申请过的权限，将会在此展示。
  - 支持对申请过的ACL权限按状态进行筛选。
  - 在草稿态，您可以编辑或删除草稿。
  - 在审核驳回状态，您可以查看驳回原因或重新申请。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/nrIWWfDoQDurAv8ErJ9XpQ/zh-cn_image_0000002789637180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EF2153BF6F7F5A38CD6DCA498B64FFFB6B22B8C2D9BE02E7C18B15CB05DB3D0)
4. 点击“ACL权限申请”，进入“ACL权限申请”页，仔细阅读注意事项后勾选“我已知晓”，选择需申请的权限，然后点击“批量申请”。
  一次最多可勾选申请30条权限。如果一次申请多个权限，这些权限的审核结果需等到所有权限审核完毕才返回。
  - 界面可选的ACL权限因当前应用类型和开发者类型等条件的不同而存在差异，请以实际展示为准。
  - 选择权限时，请关注各权限的“申请规则”，确保应用/元服务的场景与功能满足申请该权限的条件。
  - 选择权限时，请注意各权限支持的设备类型，确保软件包声明的设备类型范围不超出申请的权限支持的设备类型范围，否则将导致应用/元服务安装失败。
  - 如果应用/元服务使用的受限开放权限超出申请范围，或申请权限后使用的功能和场景超出可使用的范围，将影响应用/元服务调试或上架。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/RgQxGnkbTT6fhcvdLD6kTA/zh-cn_image_0000002818836559.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=F34B960C1F6B4F96E2A6ECB6DA421E371620C2A04F7054ACF68821D50EA3F0C2)
5. 在“新建业务申请”窗口填写申请信息，然后点击“提交”。
  - 申请界面和使用场景因ACL权限的不同而存在差异，请以实际展示为准。
  - 部分ACL权限要求提交申请原因及附件。
    - 申请原因：必填，不超过256个字符。部分权限的申请原因需按模板填写或有特定要求，请严格按界面提示填写。
    - 上传附件：选填，仅可上传1个附件，大小不超过500MB。支持文本、表格、图片、视频、压缩包格式。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Epupdu0fQZm6-gmN6-rKkA/zh-cn_image_0000002789637150.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CF0B05B3A9FC53CF982F10DB123FDED54FAAF2F65E91E1C1F294C36F8B73B71)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/iEBOpIGNQvSL0p0OPGkVXw/zh-cn_image_0000002789637164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFA26B298A3710621FCFC9F09F169976988B9680ECA7A55ED935389599CE3654)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Jg1albXPQRyZexCnKyGT-w/zh-cn_image_0000002818836565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=3666D8ACE3E30F52A6994E7835882C228B649D5EDE017DDA50950CDE227FB7F6)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/bIiyUR1JTtWtXmVSoo5oPw/zh-cn_image_0000002818836553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD903EFF354CFC313C33CB257F49EC53C1181613A6E0069F313D56A92922F18C)
  - 部分ACL权限要求提交使用场景说明及附件。
    - 使用场景：必填。请选择符合实际的权限使用场景。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/iQXBgb5OTPyzmsSsy2mTfQ/zh-cn_image_0000002818836545.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9B2162395E17213CFFB4BAFE5C77DD9B0A3CE9430F7D0444BE8C483601FC7FF)
      若当前没有符合的使用场景可选，请选择“例外场景”，并在下方“申请原因”栏提供具体说明。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/A2Jc5Jr9RVCQzwANrSBIYA/zh-cn_image_0000002818956491.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2A9667FF05A8380FABD3F04AD8C528E2873231E252A65DCE7DF4BD3EF1BB500)
    - 上传附件：选填，仅可上传1个附件，大小不超过500MB。支持文本、表格、图片、视频、压缩包格式。
  - 若申请信息未填写完成，可点击“保存草稿”，提示您“草稿保存成功”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/3jI3Os8yQBKdpweXybb3lw/zh-cn_image_0000002822366961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=31B028926179433DECEF83701DCF681C7310D701E1B981F8293B2CC5CA84E2F9)
    在“我的申请”界面，您可以编辑草稿或删除草稿。点击“编辑”进入上次未填写完成的申请界面，在此页面您可以继续保存草稿或提交申请。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/O4dqsCu2QGOz8rFvXQP7QA/zh-cn_image_0000002818956495.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=64FE8A2F3DA12ED09943D01BDF417F42274CB3E7702084E7C2309972C83A6AE9)

1. 弹出如下对话框，提示您可以创建试用调试Profile来提前试用申请的这些权限。
  如未弹出此对话框，请核实当前账号角色是否已[获取“访问调试类证书”权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-team-account-guide-0000002752529227#ZH-CN_TOPIC_0000002789634982__li554810202712)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/P0HYnI_UT1eynjo_cQPglw/zh-cn_image_0000002789637158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=63D3826F236C96B6011AAEF3BB73D044257EF6D0CAD3D6F86D312D88E8992A89)
  - 如需创建，点击“Profile页面”链接，打开创建试用调试Profile窗口，具体操作可参考创建试用调试Profile。
  - 如无需创建，点击“关闭”，进入互动中心页面，可看到申请已提交的消息。
    此入口为创建试用调试Profile的唯一途径，一旦关闭则无法恢复，只能等待ACL权限申请审批通过之后再正式使用权限，请您谨慎操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/91oju-lXSMCG3gv96-Bt9g/zh-cn_image_0000002789637186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2D33980FC8D8461E015293D6ED1804BE70C90818B7E0E9CC8F98E6A3695A618)
2. 返回“ACL权限申请”页签，可看到权限申请状态变为“审核中”。权限申请将在限定的审核时长内处理，步骤5权限申请页面会展示每个权限的审核时长，您也可以查询受限开放权限列表了解。审核结果将通过互动中心消息和邮件发送给您，请您耐心等待。
  审核通过后，对应权限的申请状态变为“已通过”。**后续您在为应用/元服务****[创建Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-profile-0000002270709473)时，****所有****获取的权限都将全部写入Profile内，****以****防止应用/元服务打包上架时因缺少相关配置导致被驳回。****权限全部写入不会影响后续的传包及上架流程。**
  ACL权限信息需要添加到Profile中，建议您在创建Profile前先完成ACL权限申请。如果在创建Profile后ACL权限又有变化，需重新创建Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/iZC-RlFIRGmgYMzTXwtTaw/zh-cn_image_0000002818836549.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=17F35EFF08E46AA9D09BCCB47762EB81D4A004E3C618640E844726ECC4966868)

#### （可选）创建试用调试Profile

ACL权限审核等待期间，您还可以创建试用调试Profile来提前试用您申请的这些权限。试用调试Profile有效期为5天，到期即失效。一个应用/元服务最多支持创建5个试用调试Profile。

您必须先提交ACL权限申请，才能创建试用调试Profile。不支持直接创建试用调试Profile。

具体操作指导如下：

1. 在提交ACL权限申请后弹出的提示框中，点击“Profile页面”链接。
  如未弹出此对话框，请核实当前账号角色是否已[获取“访问调试类证书”权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-team-account-guide-0000002752529227#ZH-CN_TOPIC_0000002789634982__li554810202712)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/CBxHlf7qQPGPd_2ETJzG_w/zh-cn_image_0000002789637160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF42D5503968E51EE3A4991D18096252C604FF1CBC8278241915ED8963670AD6)
  提交ACL权限申请后，若界面提示当前应用/元服务的试用调试Profile数量已达到上限，您可先前往“证书、APP ID和Profile > Profile”页面删除部分试用调试Profile，下一次提交ACL权限申请时便可创建新的试用调试Profile。
2. 进入“添加试用调试Profile”页面，配置Profile信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/-6QtkKrAQoGEV9G4p_70TQ/zh-cn_image_0000002818956461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=06F40EFC4C429DDF7A5AB586A017C4FEDA0DE68B1A4EC0C950C634D76D9C08D4)
  | 参数 | 说明 |
  | --- | --- |
  | 应用名称 | 自动带入之前申请ACL权限的应用/元服务名称，不可更改。 |
  | 包名 | 自动填充，不可更改。 |
  | Profile名称 | 不超过100个字符。 |
  | 类型 | 固定为“试用调试”。 |
  | 选择证书 | 点击“选择”，选择一个[调试证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-cert-0000002283256797)。 注意： 仅支持选择调试证书。 |
  | 选择设备 | 点击“选择”，选择一个或多个[调试设备](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-add-device-0000002283189937)。最多可选择100个设备，已删除的设备不可选。 |
  | 申请权限 | 申请中以及之前已获取的所有ACL权限将会全部写入试用调试Profile。点击“查看”，可以查看权限详情。 |
3. 核对Profile信息无误后，点击右上角“添加”，试用调试Profile创建成功。点击“下载”，将生成的Profile保存至本地，供后续签名使用。
  Profile创建成功即为“生效”状态。若Profile状态变为“失效”，表示当前Profile已不可用，您需要重新创建Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/S97NasNOQiO3fNuw1Laviw/zh-cn_image_0000002789797098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A3C0B226F5C0672D196E512A3E76E4AE170E01427EC0C511906C712DB28E6F9)
4. （可选）“生效”状态的试用调试Profile还支持修改Profile绑定的调试设备。点击“编辑设备”，重新选择调试设备即可。
  - 修改调试设备后，会生成新的试用调试Profile，请在生效后重新下载试用调试Profile。
  - 如后续需添加新的调试设备，请先参考注册设备将新设备添加到设备列表，再点击“编辑设备”新增选择该设备，之后重新下载试用调试Profile即可。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/2csZW6v1T769dw3o5WWVUw/zh-cn_image_0000002789797106.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=A459B79F5864A42A89D117AC01A999ECB9054B7756442EAC7A890DDDFBFD50A6)
