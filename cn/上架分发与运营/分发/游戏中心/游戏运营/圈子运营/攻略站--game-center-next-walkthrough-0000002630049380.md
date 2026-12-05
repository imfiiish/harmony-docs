---
title: "攻略站"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-walkthrough-0000002630049380
fileName: game-center-next-walkthrough-0000002630049380
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏运营 > 圈子运营"
updated: "2026-10-14 08:50:26"
---
# 攻略站

游戏中心攻略站可以为玩家提供一个系统化、可视化的游戏攻略宝典，帮助玩家更高效便捷的查看各类型攻略，赋予玩家更完整的游戏体验。开发者可以通过魔方创意自行搭建具体内容。

#### 展示场景

|  |  |  |
| --- | --- | --- |
| 详情页——攻略 | 圈子——攻略站 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/U2NGmfmCSWKUiPSjd8jI7w/zh-cn_image_0000002630405756.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8044CA3BD27C7D5426FE4230F7EE08FCD47ADE100A0CF33195237157E317866) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/w_A8DgfeS7KhbCeX3fyJrg/zh-cn_image_0000002660645009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0158676481E70322333194C9B1F943ECF66D997B399B8DDC49C2261ABE36AB5) |  |

#### 前提条件

- 您已成功创建游戏，支持设备为“手机”。
- 使用内容场景管理功能需已开通圈子。

#### 在玩页面搭建流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/RX_OZ3g8S2qRUWZ5s2V11Q/zh-cn_image_0000002630245848.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=3057D1E1085DF5BA7AA2CDB1D6D905A6AE938C1A0721146609CD23FBD1F5B317)

| 步骤 | 说明 |
| --- | --- |
| [内容创作](#section179510491422) | 创建内容作品，用于后续在玩魔方页面搭建时配置使用和场景子内容添加。 |
| [场景创建](#section1021293219914)（可选） | 创建场景，可用于后续在玩魔方页面搭建时配置使用。 |
| [新建在玩页面](#section135935152518) | 创建并配置您的在玩页面。 |
| [魔方创意页面搭建](#section1184968123215) | 使用魔方创意工具搭建在玩页面内容。 |

#### 战绩资产接入方式

| 方法 | 说明 |
| --- | --- |
| [配置URL地址](#section51331312124210) | 配置相关URL地址，自动接入玩家战绩或资产数据。 |
| [上传游戏资源](#section334820230395) | 上传及管理战绩资产相关的游戏资源。 |

#### 内容创作

您可以在HarmonyOS 开发者中心创建并管理自己游戏相关的内容作品，以用于后续在玩页面的配置。具体操作请参见[内容创作管理](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-column-operation-app-0000002660168719)。

#### 内容场景管理

内容场景管理支持配置场景和对应的子内容，提升在玩服务页面的内容深度。在页面搭建时选择组件进行场景ID关联，可自动获取并展示该场景下配置的子内容。

#### 新建内容场景

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/anz4KFs7TleHzqm1CZBa9w/zh-cn_image_0000002738027504.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B3C66945D6AFCE7AB1F1E9920EDCC44EA100532E71B53408DED96FB92989BE5)，在筛选列表中选择应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 内容场景管理”，点击“创建内容场景”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/rw1EQX70Qa2YQEP3b5KEmg/zh-cn_image_0000002767707085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=471FE26433FDB3562D3A35E055F8C685AE4DA106259EBC2FD073CB6408FD9E83)
3. 在“ 创建内容场景”弹窗中填写“场景名称”，点击“确定”完成创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/ZHTPih5VRQuetFztQ9YkYQ/zh-cn_image_0000002630405758.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EDA7BDECB9EA5E0D3859D56F7D3FDB8A753EA30317E62252DBA67E291B45EF0)

#### 编辑子内容

创建好内容场景后，您可在该内容场景下添加、删除子内容。

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/h-DqSQ7CRK6v7RHBRhqOfw/zh-cn_image_0000002767547125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC0B05BDE6704F309F11BD2CB8133419DD4B75E4A3AC7397B9E18E0E6CD477CC)，在筛选列表中选择需要编辑子内容的应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 内容场景管理”，在内容场景列表“操作”列点击“编辑子内容”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/1vb-8FvDT8KOSsHtooMPjA/zh-cn_image_0000002660645011.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=D915D99A699457B3A265870F5353D02BF0AE03DA6C17C102B504047AFF5F11E5)
3. 在“编辑子内容”页面可通过“查询添加”和“导入”两种方式添加子内容。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/8JI_Ys5YRuGl6PFFGC11gg/zh-cn_image_0000002630245850.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9726AA3D1B3A0788FDE869A3D5DF38F48B723B00660E374055A9F45A5DDF3EA)
  - 查询添加
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/cNGcM2-pQGS5ys_tLtiqCQ/zh-cn_image_0000002660525083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4FAE04291D44992ADF51443DD9BC776C2762E57FAC77E0958C4A304BC903488)
    支持通过内容发布时间、内容ID等条件查询子内容，点击列表“操作”列“添加”添加单条子内容或勾选多条后点击“批量添加”。
  - 导入
    在页面下载Excel模板，按要求填写内容。点击“导入”上传已填写模板文件，完成批量导入。

#### 页面样式管理

页面样式管理是在玩服务的基础配置，通过上传素材、拖选组件，来搭建整体页面框架。

#### 新建在玩页面

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/BPiICWdEQqKtAeUQeoV3Jg/zh-cn_image_0000002738187856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CDE3C3F7870CF52B19A09AAEDE782CABA9F52C07ABDEB980356BEE5A20F6FF3)，在筛选列表中选择需要新建在玩页面的应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 页面样式管理”，点击“创建在玩服务页面”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/iHN2jbK9R7qCVOL11ID4dQ/zh-cn_image_0000002767547435.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCE51FBAF82C862F9EDE187855562499E816C222AD679D0E8115F096D58705C2)
3. 在“页面样式管理”详情页按照提示填写信息，完成后点击“提交审核”或者“保存草稿”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/hcNDooHJTmWNVNG94eJOlw/zh-cn_image_0000002660645013.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=90B1E950AF5A3EB74DB8A0B57534E64529A745439D1DA5942DC278EDED081FDB)
  | 参数 | 说明 |
  | --- | --- |
  | 头图素材 | 头图素材要求如下： 格式：JPG、JPEG、PNG尺寸：宽高比16:9，建议1280*720px大小：200KB以内图片需要做蒙层处理，蒙版占卡片1/2高，与卡片底对齐，由上至下100%不透明至0%不透明，示例及蒙层处理方式见下文最多可上传1张图片 说明： 该素材可能会被其他资源位关联使用。 |
  | 在玩服务内容区域 | 点击“前往创建”进入魔方创意页面。 说明： 前往编辑并保存编辑页后，需要返回到当前页完成提交，否则修改不生效。具体魔方创意操作请参见[在玩服务魔方创意](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-creatives-ideas-0000001429732169)。 |
  头图示例：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/EqJkBwSSShmVZXbMO6k_nw/zh-cn_image_0000002630245852.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=08EDAC33BCCF4B085A453C3EA3861B0FEBA5A57308AF86872699958AE6C7B1B8)
  头图蒙层如何处理？
  1. 取头图主色为C1(H1,S1,B1)
  2. 根据C1的色相(H1)，来判断使用的颜色C
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/0JXk_h8NSjuP9DpExtmbSw/zh-cn_image_0000002660525085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F9963D9DBBE448916837D3EB50530A7FE0F2528B1B0A368426EB8C4CD1AB166)
  3. 根据颜色C做渐变蒙层
4. 提交审核后，华为工作人员审核预计需要2~5个工作日，请耐心等待。审核结果可在列表查看，如果审核通过，页面将会直接在客户端展示上线。审核中如需修改内容可点击“撤回”后再重新编辑。

#### 编辑在玩页面

您可对不处于审核状态的已创建在玩页面进行编辑，更新已填写内容。

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/JBBxN2TeTSWTumAKx6cKpA/zh-cn_image_0000002767547791.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C53A7371B566F2E99F5BAE722F8028F221F36DA39891DBF6F3D55E7454EB339)，在筛选列表中选择需要编辑在玩页面的应用。
2. 选择“推广运营 > 内容运营 > 页面样式管理”，在页面列表“操作”列点击“编辑”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/-rwGyZkLTVKxkdo_Fo7uig/zh-cn_image_0000002738188320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A30007C19749A3A8011F0991A1B56D62CC7708651D6FB2D21D4E411DF94D067)

#### 页面状态

- 草稿
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/RAJhLnqmSE-P8PFbvcjJGQ/zh-cn_image_0000002660645015.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E1D4DE733C6476C2B139DC0E9E36FCBFE090B8925633AAC2272646B25B344B9)
  创建页面编辑后点击“保存草稿”，页面为“草稿”状态，可再次进行编辑。
- 审核中
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/PZprd9ueSzms4wzrupe88Q/zh-cn_image_0000002630245854.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA979AE968210EC4E4AA88D1CF126E913E63D55DF01A2A1704350CEF1C190AC5)
  页面“提交审核”后为“审核中”状态，如需修改内容可点击“撤回”后再重新编辑。

- 审核通过
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/lJ5F3HbdRXaayqCp9f56WA/zh-cn_image_0000002660525087.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E44B74DB33C6E0C94D90943E7825EBF42E66490E62AC8320DA11EDA0F99ABE03)
  审核通过，页面将会直接在客户端展示上线。
- 审核未通过
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/A5jK9MzAQ-e9KAjH8o0JHQ/zh-cn_image_0000002630405764.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=F234940FCC0466F5150E05D39737B866F6892DCEB37DB4F0A4CC5355CED1DCA6)
  若审核未通过，您需重新编辑内容后再提交。
- 更新
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/0_d85LQETzq-S0fLC2wCPg/zh-cn_image_0000002660645017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=3908E670B9F9058246E44996070C15A058DFD2090AA396BE98EFE5DF9C558637)
  已有审核通过上线的页面情况下可再次新建草稿在玩页面，提交审核通过后替换当前已上线在玩页面。
- 已下线
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/PVaYlvTERxC0MqZCtzJYig/zh-cn_image_0000002630245856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9186E4C3A9B69C0F42961EA05D9341616B79C9D2DE114E820B1CEC3C7C90F328)
  已上线的页面如果发现问题，运营会进行下架操作，您可以根据下线意见修改后重新提交。

#### 战绩资产接入

战绩资产接入是通过接入玩家的战绩或资产数据，将玩家的战绩、资产在“游戏中心 > 在玩tab”进行展示。

#### 配置URL地址

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/UrPzllFySdq1p6NjhtuIKw/zh-cn_image_0000002738188564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A281B0269A1AE987A4DB6166E68749762282F0E6EA6EC6C6B0BBB3D6EA95BF6)，在筛选列表中选择需要配置URL地址的应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 战绩资产接入”，选择“url地址配置 > 数据拉取”。在“url地址配置”按照提示填写信息，填写完成后点击“下一步”到测试期。
  填写的URL地址要求以https://开头的有效的URL，不可以携带端口号，且不可以包含“..”、“@”等特殊字符。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/tsaN7trzSvW23xpbnl2_dA/zh-cn_image_0000002738028892.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B66F9EF14F8B1EF0AAC4B10D2D97AC2A63440E8E714432802E9475C78395C17)
  | 参数 | 说明 |
  | --- | --- |
  | [查询游戏概要信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-summary-0000002022225249) | 请填写可以查询到玩家在游戏内概要信息的URL地址，主要包括玩家基本信息和战绩信息总览。 |
  | [查询战绩筛选标签](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-label-0000001985625670) | 请填写可以查询到当前游戏内可用于筛选的战绩标签的URL地址。 |
  | [分页查询玩家战绩](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-scores-0000001985465938) | 请填写可以分页查询玩家战绩信息的URL地址。 |
  | [查询资产概要](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-asset-summary-0000002022105729)（可选） | 请填写可以查询到玩家在游戏内资产概要信息的URL地址。 |
  | [查询资产明细](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-asset-details-0000002022225253)（可选） | 请填写可以查询到玩家在游戏内资产的具体信息的URL地址。 |
  | [批量查询玩家基本信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-basic-info-0000002038975322) | 请填写可以批量查询玩家在游戏内全部账号基本信息的URL地址。 |
  | [批量查询玩家角色信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-role-info-0000002075016173)（可选） | 请填写可以批量查询到玩家在游戏内角色信息的URL地址。 |
3. 点击“新增账号”，在弹出的提示框内输入用于测试的华为账号的手机号或邮箱，点击“确认”添加测试账号。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/tZKHg9TgQ_GEjV5NIUVgBg/zh-cn_image_0000002767548551.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2CCD9AEF528F541042281741A0595ECAC9D079EA0F324908FBE46DD899AA417)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/OS0vDQKSQ5Or0Qp6m40YCQ/zh-cn_image_0000002767708459.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=D66AC3BCB15EE0DCF4EAE6D813E8FB0379A9824C680118BAE350121FB1671DD9)
4. 点击“提交测试”，提交用于测试的华为账号。点击提交测试账号后，至多等待15分钟，可以在登录测试账号的华为手机上检查您的游戏上线战绩页面后的效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/zQR4ZjL-SSKIBSef2D_Vuw/zh-cn_image_0000002660645019.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=D949DE61F0D916085CCE543D578B7B90595F19A86E4698D6791D1502F0C04592)
5. 在游戏中心客户端验证页面效果没有问题后，在HarmonyOS 开发者中心“战绩资产接入 > url地址配置 > 数据拉取”页面中点击“已验证OK，正式上线”将当前战绩资产页面提交上线。如果出现问题需要进行调整，请点击“返回”回到配置期重新填写URL地址信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/QvgnkHakRw2Hgv0XUiomHQ/zh-cn_image_0000002630245858.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=28303CFAFFEE27CA22C515F696D78C6B1C480DBF2DAA7093FC15F10813D6FF1D)
6. 正式上线后，您可以前往游戏中心客户端“在玩tab > 头部卡片”进行查看。如需重新配置相关地址，请在HarmonyOS 开发者中心“战绩资产接入 > url地址配置 > 数据拉取”页面中点击“一键返回”，返回配置期重新配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/Re4snAJkT0qZSaqy-YvAAw/zh-cn_image_0000002660525091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=12D086E058F4C1DD11DE1BA661E45C82DC47BCCF0C4A05E3342C3E1DFA99D6A7)
  如果对战绩资产页面接入有疑问，请先咨询华为平台运营人员。

#### 上传游戏资源

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/vcYpff8qS8au9jvTSnus1g/zh-cn_image_0000002767708801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E255F508C5D5BF94A40E18DC5C9AFA453DDE39CD14928ADE750CBE14B8DC735B)，在筛选列表中选择应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 战绩资产接入”，选择“游戏资源管理”。点击“上传资源”，在窗口内选择需要上传的资源。
  - 可批量上传多个文件，上传的资源名称重复时会对已有资源进行更新。
  - 仅支持上传图片，大小不超过500KB，格式支持JPG、JPEG、BMP、PNG。用于右上角勋章展示的图片需均保持相同的尺寸和1:1的宽高比，否则页面展示可能会失真。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/oiRZAEA8SW-6aGPF6cNDuQ/zh-cn_image_0000002767708957.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D77CB859CDBAA01D3B08B9DAAEAB36ADFAEAC39D3A33A9FDB42499EF8762353)
3. 资源上传完成后，您可以在游戏资源管理页面查看资源信息和机审结果，以及对资源进行更换、删除操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/pp5bGk2fRnuOCAxXtqIMlw/zh-cn_image_0000002660645021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EED04F784770BF82F19F9816BA192B399CBC01AB6BC661DF8D83D6ACA4A552B)

#### 定期维护说明

如果您的在玩页面长期没有更新，我们会进行下线操作。

#### 魔方创意

在玩编辑页面点击“前往创建”会打开魔方创意页面，魔方创意指导手册请参见[在玩服务魔方创意](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-creatives-ideas-0000001429732169)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/xkKFX6B0TcmubU1GjmEZSw/zh-cn_image_0000002630245860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BC07C863E2E035D01ED8363A1FB52247C618AFA89FE0AC3E4BF6A3882B30168)
