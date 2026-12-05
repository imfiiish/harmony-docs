---
title: "在玩服务管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-playing-operation-harmonyos-0000002006382961
fileName: game-center-next-playing-operation-harmonyos-0000002006382961
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏运营 > 内容运营 > 在玩服务"
updated: "2026-10-16 08:20:10"
---
# 在玩服务管理

游戏中心【在玩】专区展示玩家已安装游戏的资讯、攻略、游戏资产、用户数据和小工具等信息。华为游戏中心向您开放自主管理在玩服务页面能力，您可以轻松更新相关内容，让玩家更好地了解和体验您的游戏。

#### 展示效果

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/I-FPbmYDR1qvXGJQug140Q/zh-cn_image_0000002699632384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=417D6CB506B11B4029E315E2FC33F561E1ECC8F6F758F97AEA55D1998F338749) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/d5n4zIysQLSO7tQt_bgfZA/zh-cn_image_0000002729271657.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC156F68EB8478B16D8F61525115C7845C73014FD136FEEBDAEFD107B83418FD) |

#### 前提条件

- 您已成功创建游戏，支持设备为“手机”。
- 使用内容场景管理功能需已开通圈子。

#### 在玩页面搭建流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/uTRyw7_fTkmT_PP5BprkOQ/zh-cn_image_0000002729391617.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4DEFAEA54F803CDF9178A59AB1678619CFAC7FB6E15BAE585F5E74A924A34B8)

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

您可以在HarmonyOS 开发者中心创建并管理自己游戏相关的内容作品，以用于后续在玩页面的配置。根据主体部分所属类型，内容可分为“图文内容”、“视频内容”与“动态内容”，各自的定义如下：

- 图文内容：主体部分为文章正文，由文本、图片（支持多张）、视频自由组合。
- 视频内容：主体部分为1个视频，正文部分为文本，正文不支持添加视频、图片，支持添加话题与投票。
- 动态内容：主体部分为文章正文，正文部分为文本，正文不支持添加视频、图片，支持添加话题与投票。

#### 功能入口

登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击首页上方的搜索按钮，在搜索栏中搜索“内容创作管理”，点击进入“内容创作管理”页面。

#### 创建内容

1. 进入“内容创作管理”页面后，点击“内容创作管理 > 内容管理”。
2. 点击右上角“发布”，进入内容编辑页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/8jlyzuh7RbKwIsASwZpkFQ/zh-cn_image_0000002739735972.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=63CE55D02D1BC9E03EFB2B66E7F3ABDB8C910079F9F7F78FF3F7BF49911F27CB)
3. 在内容编辑界面进行内容创作。
  - 发文章
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/_ZYaRmgNQ4SeB48b5Vz1DQ/zh-cn_image_0000002697101262.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F00CB9F25963C086FB01CD198E2E84C1CB707E95EA06C83F58CA69BCA41578D)
    | 参数 | 说明 |
    | --- | --- |
    | 标题 | 1~60个字符。 说明： Harmony 4.0及以下版本游戏中心客户端暂不支持展示以下功能：标题式样、背景色、引言、文字对齐和视频。 |
    | 正文 | 使用编辑器进行内容主体撰写。最多10000个字符。右侧可预览查看内容展示效果。支持如下功能组件： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/73miEQHHQrqSwujeLyg52A/zh-cn_image_0000002726860597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0E2E8920E4ED5B91ADB7055FA0B3FAEFA14ABA6D45F6D87EBEABDE563544B99) 游戏组件：支持通过AppId搜索游戏插入正文。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/NT9XyDNfSdWZVAzHi0gzeQ/zh-cn_image_0000002697261158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=82D0131B7F99D0B3709E435386AD38302F1FAD38E6D054C25DFD3BD6DB486344) 插入活动：支持通过活动ID在正文中插入活动。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/jyT4kj15R-acvAapR7GxxA/zh-cn_image_0000002726980557.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C801D491323A11A1EC1EF7994630BF11350E9A8B57079B134CD0DDA0BEEE5E0) 插入投票：支持添加文字类型、图片类型或帖子类型投票。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/du5JLezTQG-hCXn96LJ-sw/zh-cn_image_0000002697101268.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=B718FD224DFC72C0E65C2707221076FCC8B0D3BAAB22AD77C6CAF8F9660C14F3) 插入话题：支持搜索已有话题或新建话题插入正文。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/XIzRryAET_-Vr590kLpGyg/zh-cn_image_0000002726860601.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=8767A6F0AD9D0F9E0368740B3954C721035564F66A5E4EE2DA2E01F594E45834) 导入：支持选择docx类型文档导入内容到正文中。 说明： 正文中插入图片不超过三十张。单张图片不超过10M。 |
    | 封面图片 | 只能上传1张图片，要求如下： 尺寸大小不能低于160*160px。单张图片的大小不超过10MB。格式支持jpg、bmp、png、webp。 |
    | 相关文章 | 选择相关文章，最多添加10个。 |
    | 发布至论坛 | 选择需要发布的论坛。 说明： 内容一旦发布或保存草稿，论坛版块信息不可更新。 |
    | 发布时间 | 可选“立即发布”或“定时发布（仅支持指定2h-7天内）”。 |
    | - | 勾选是否包含AI生产内容。 |
  - 发视频
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/LmXpSZSHTB-fNtbzdlY8Eg/zh-cn_image_0000002697261164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B5B9B6E3DFF0B71959B0CD189ECBE405576FD38E8AB7D9FA8F6C336F67C691E)
    | 参数 | 说明 |
    | --- | --- |
    | 标题 | 1~60个字符。 说明： Harmony 4.0及以下版本游戏中心客户端暂不支持展示以下功能：标题式样、背景色、引言、文字对齐和视频。 |
    | 视频简介 | 1~1000个字符。 |
    | 话题 | 插入话题。搜索已有话题或新建话题插入视频简介中。 |
    | 投票 | 插入投票。支持添加文字类型、图片类型或帖子类型投票。 |
    | 视频 | 添加视频，最大支持1GB视频文件，推荐使用mp4、mov格式。 |
    | 封面图片 | 只能上传1张图片，要求如下： 尺寸大小不能低于160*160px。单张图片的大小不超过1MB。格式支持jpg、bmp、png、webp。 |
    | 相关文章 | 选择相关文章，最多添加10个。 |
    | 发布至论坛 | 选择需要发布的论坛。 说明： 内容一旦发布或保存草稿，论坛版块信息不可更新。 |
    | 发布时间 | 可选“立即发布”或“定时发布（仅支持指定2h-7天内）” |
    | - | 勾选是否包含AI生产内容。 |
  - 发动态
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/9EmV95DuTq-MXhBXjd2niw/zh-cn_image_0000002726980563.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DD60DE52E9A3424758AF107DB32400243E310DCC2CB65E19571809A1868C83D)
    | 参数 | 说明 |
    | --- | --- |
    | 标题 | 1~60个字符。 说明： Harmony 4.0及以下版本游戏中心客户端暂不支持展示以下功能：标题式样、背景色、引言、文字对齐和视频。 |
    | 正文 | 1~1000个字符。 |
    | 话题 | 插入话题。搜索已有话题或新建话题插入动态正文中。 |
    | 投票 | 插入投票。支持添加文字类型、图片类型或帖子类型投票。 |
    | 图片 | 最多可上传9张图片。 |
    | 发布至论坛 | 选择需要发布的论坛。 说明： 内容一旦发布或保存草稿，论坛版块信息不可更新。 |
    | - | 勾选是否包含AI生产内容。 |
4. 点击“保存草稿”将已编辑内容保存，或点击“发表”将内容提交审核。

#### 管理内容

1. 登录HarmonyOS 开发者中心，点击首页上方的搜索按钮，在搜索栏中搜索“内容创作管理”，点击进入“内容创作管理 > 内容管理”页面。
2. 页面展示已创建的内容列表，可切换页签查看动态内容、文章内容和视频内容。点击操作列的“编辑”和“删除”可对内容进行二次编辑或删除操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/E5XF7Wp3QE29_Xo2AhuQ1g/zh-cn_image_0000002769339599.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=710632980A8ACFC9FBC4DC4E678B82CD5A77C6BF242FF95153BE4992ECC449E3)

#### 内容场景管理

内容场景管理支持配置场景和对应的子内容，提升在玩服务页面的内容深度。在页面搭建时选择组件进行场景ID关联，可自动获取并展示该场景下配置的子内容。

#### 新建内容场景

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/kotwXiPsSn-OD3qotevuew/zh-cn_image_0000002767549487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=D249B2204D3566C77D1797F7F3B48FF5A07CBEFCC27CC21640068B0A7E9CC32F)，在筛选列表中选择需要新建内容场景的应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 内容场景管理”，点击“创建内容场景”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/NPNFHCbKQlezy4wOGdvvqw/zh-cn_image_0000002762402780.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=74813FC40D012CBE13B5D4499DABF379AAD4961C8E9D7D03318FB6D0DA909092)
3. 在“ 创建内容场景”弹窗中填写“场景名称”，点击“确定”完成创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/YJb4hvArSAy04KPMYm8F_A/zh-cn_image_0000002699632394.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=48720E3C63A2CF94DA256E2EBEF537D7423DCB07F5059AC13592F2F6B59792FA)

#### 编辑子内容

创建好内容场景后，您可在该内容场景下添加、删除子内容。

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/MTApYJsMQSqWGNrIxFsQ-w/zh-cn_image_0000002738191530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=451DDB43DAFF3D1D749297BA418946854EA99E2A3BA62EC523BC6B60AAAA1915)，在筛选列表中选择需要编辑子内容的应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 内容场景管理”，在内容场景列表“操作”列点击“编辑子内容”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/AvmHxrP0QP-AS4LpToun0A/zh-cn_image_0000002791804181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=8836550AB16E9105F79BDE27BB2324923882AC41B3C69E85D7FF7BCA925989C7)
3. 在“编辑子内容”页面可通过“查询添加”和“导入”两种方式添加子内容。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/ieqFsY9xQ5KNOT0b0IRBag/zh-cn_image_0000002733785464.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EF9A5661E4387325F92C89F6E5AC660FF6D0A995878569421346509AB13FD0B)
  - 查询添加
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/X3d6FC38Snyg6PzxDtnI1Q/zh-cn_image_0000002763185149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=112CB0A12B9C9E5A1FE725664B9A537425EC667E8B29BD8DD4F3BD37F5ECB0B7)
    支持通过内容发布时间、内容ID等条件查询子内容，点击列表“操作”列“添加”添加单条子内容或勾选多条后点击“批量添加”。
  - 导入
    在页面下载Excel模板，按要求填写内容。点击“导入”上传已填写模板文件，完成批量导入。

#### 页面样式管理

页面样式管理是在玩服务的基础配置，通过上传素材、拖选组件，来搭建整体页面框架。

#### 新建在玩页面

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/kTjjFj6uQUKKoiw3IOwuTg/zh-cn_image_0000002725034992.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A0E1BE413B4287178B3EDE452CD074965D71B1D9DD82567F2B6039E25070B83)，在筛选弹窗中选择目标应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 页面样式管理”，点击“创建在玩服务页面”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/Ueyx31EcSnaCYyzOgdDUxA/zh-cn_image_0000002762566480.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=33CA1AA30D1C961569F1A6BB692C149AAFDC5E21A0BD76FEDE1C2FA4140F1824)
3. 在“页面样式管理”详情页按照提示填写信息，完成后点击“提交审核”或者“保存草稿”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/FzR6ful5SPyT11SbcVUwKg/zh-cn_image_0000002763185183.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD0A3511E584CC79F39F6C26C8918124AB45A96C8B336F29835D0E4769B389FC)
  | 参数 | 说明 |
  | --- | --- |
  | 头图素材 | 头图素材要求如下： 格式：JPG、JPEG、PNG尺寸：宽高比16:9，建议1280*720px大小：200KB以内图片需要做蒙层处理，蒙层占卡片1/2高，与卡片底对齐，由上至下100%不透明至0%不透明，示例及蒙层处理方式见下文最多可上传1张图片 说明： 该素材可能会被其他资源位关联使用。 |
  | 在玩服务内容区域 | 点击“前往创建”进入魔方创意页面。 说明： 前往编辑并保存编辑页后，需要返回到当前页完成提交，否则修改不生效。具体魔方创意操作请参见[在玩服务魔方创意](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-creatives-ideas-0000001429732169)。 |
  头图示例：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/rqadulXeTLef2jDMQakkrw/zh-cn_image_0000002729391623.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCC5138D2C865691C9D1467495AF50B20CCAC62B27F0CF50B0A0C0252229DF1A)
  头图蒙层如何处理？
  1. 取头图主色为C1(H1,S1,B1)
  2. 根据C1的色相(H1)，来判断使用的颜色C
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/wdPvJbdHQ9a98TL8YUjbtw/zh-cn_image_0000002699792292.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CC77227AE225670616E81DF5F90B31B36736128C1C953C5E87F01D26B6C07B1)
  3. 根据颜色C做渐变蒙层
4. 提交审核后，华为工作人员审核预计需要2~5个工作日，请耐心等待。审核结果可在列表查看，如果审核通过，页面将会直接在客户端展示上线。审核中如需修改内容可点击“撤回”后再重新编辑。

#### 编辑在玩页面

您可对不处于审核状态的已创建在玩页面进行编辑，更新已填写内容。

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/hpOkKL7jTHG-mUosVqQvKg/zh-cn_image_0000002725046064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA2B6AED6CBBE3DE5F8EB84092E87DDF3D918A2794CEFDC2E6FAED1D7A714BE4)，在筛选弹窗中选择目标应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 页面样式管理”，在页面列表“操作”列点击“编辑”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/WmaURneWTPulj9S-qM3yMg/zh-cn_image_0000002762569674.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=C433149B6900E4B6ECB3E4AB35F8D2B1AF70E22702D1AA162391E3134076AF36)

#### 页面状态

- 草稿
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/YWSPmTSPQEK7FE10DGwgYA/zh-cn_image_0000002729271671.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF455AAF1443640F6677897F145920B0153AAE89F73964FD17974B15FA358F1D)
  创建页面编辑后点击“保存草稿”，页面为“草稿”状态，可再次进行编辑。
- 审核中
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/tZSmS7-lTqublGh5B0CwsQ/zh-cn_image_0000002729391625.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=52DB906396A65C97CBE498828A473A7F49D35A7101AAE1A978F2CA461E029DA9)
  页面“提交审核”后为“审核中”状态，如需修改内容可点击“撤回”后再重新编辑。

- 审核通过
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/RGKNpCy3RT-M66C7xtXfcg/zh-cn_image_0000002699792294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B80338311B46226D97CB02917AF2769B0D1BC7B0F0F7549480787316A69FFE7)
  审核通过，页面将会直接在客户端展示上线。
- 审核未通过
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/dfXmBcpjSLisdokxEbycrg/zh-cn_image_0000002699632400.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFCC7088ACC9296CDEE6585773FA3708FF133939BD13A8AF58599700D45C500B)
  若审核未通过，您需重新编辑内容后再提交。
- 更新
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/4HcQ-GgFSpivdt2l0ad2DQ/zh-cn_image_0000002729271673.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=34BF59F50DD2197194FF978CBBFC4F6385D89C81A29DBB5A86286393069F96D7)
  已有审核通过上线的页面情况下可再次新建草稿在玩页面，提交审核通过后替换当前已上线在玩页面。
- 已下线
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/i_NNNbUrT0WeIY1oCYvyjA/zh-cn_image_0000002729391627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=1ACA9C7DE145046A474CA862DA93B9FB0C74DA095716816EF9021E5140C450AF)
  已上线的页面如果发现问题，运营会进行下架操作，您可以根据下线意见修改后重新提交。

#### 战绩资产接入

战绩资产接入是通过接入玩家的战绩或资产数据，将玩家的战绩、资产在“游戏中心 > 在玩tab”进行展示。

#### 配置URL地址

1. 登录HarmonyOS 开发者中心，点击“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/gjAPr6--Qd-_ovEao7uqng/zh-cn_image_0000002725206000.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B3214D50249C67C12690D08923636AA15951E134DFB8A989D27437239A1B334)，在筛选弹窗中选择目标应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 战绩资产接入”，选择“url地址配置 > 数据拉取”。在“url地址配置”按照提示填写信息，填写完成后点击“下一步”到测试期。
  填写的URL地址要求以https://开头的有效的URL，不可以携带端口号，且不可以包含“..”、“@”等特殊字符。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/znTkKulZSLWVbQX_dmRd8w/zh-cn_image_0000002733785652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD0CC92E05F6404746BFD6F97F9EEA325935DEAC83CE906B9497576E3904B2D1)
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/mf3CGeD_Sa2p_ibLJxxbXg/zh-cn_image_0000002764919083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=377D87324100D384F966BB90151F4F02575F361B6BB0C0AC676E4F2936DA1D90)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/VlS3mFSfRBW9kTe31wcihw/zh-cn_image_0000002764919127.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4A92910BB0352D79461E261351DE77E1B9DF726846E7DE6DA3D91BDA3393EDC)
4. 点击“提交测试”，提交用于测试的华为账号。点击提交测试账号后，至多等待15分钟，可以在登录测试账号的华为手机上检查您的游戏上线战绩页面后的效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/Stsr7qUvRXC8o8waLxBJwQ/zh-cn_image_0000002724879556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=F017D512E4C728F099DCD1FC7204BD2292EA313C146BAF59E1EDC9FEDABA02F4)
5. 在游戏中心客户端验证页面效果没有问题后，在HarmonyOS 开发者中心“战绩资产接入 > url地址配置 > 数据拉取”页面中点击“已验证OK，正式上线”将当前战绩资产页面提交上线。如果出现问题需要进行调整，请点击“返回”回到配置期重新填写URL地址信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/7RBHJCCdQmuLoWhB9tM65w/zh-cn_image_0000002724879586.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=D483CB411684E32A466EA3F622678C2B885F106AE3FC1611AFB0598A45E7EC99)
6. 正式上线后，您可以前往游戏中心客户端“在玩tab > 头部卡片”进行查看。如需重新配置相关地址，请在HarmonyOS 开发者中心“战绩资产接入 > url地址配置 > 数据拉取”页面中点击“一键返回”，返回配置期重新配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/kf6d6HP2Sdyh3wm2vz7upg/zh-cn_image_0000002754439547.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFC2BE50ADBB019689F85DD5357DD90B37AF3E70ECFE72B9DE2EC871BF5F12F8)
  如果对战绩资产页面接入有疑问，请先咨询华为平台运营人员。

#### 上传游戏资源

1. 登录HarmonyOS 开发者中心，点击“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/16dW39upTymXMyaRsvisXw/zh-cn_image_0000002754645711.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=D65198EA8E24FFD32DC1C0735A7E5781D07BAFA0B0D385672D165DA1C68AE5CC)，在筛选弹窗中选择目标应用。
2. 选择“推广运营 > 内容运营 > 在玩服务管理 > 战绩资产接入”，选择“游戏资源管理”。点击“上传资源”，在窗口内选择需要上传的资源。
  - 可批量上传多个文件，上传的资源名称重复时会对已有资源进行更新。
  - 仅支持上传图片，大小不超过500KB，格式支持JPG、JPEG、BMP、PNG。用于右上角勋章展示的图片需均保持相同的尺寸和1:1的宽高比，否则页面展示可能会失真。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/korND0JMTOGfUpkkP-LDJQ/zh-cn_image_0000002733785862.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF216E6C143B9D869959BEAAE3DAB736707735821B1F1E1632EF87864CA36FAD)
3. 资源上传完成后，您可以在游戏资源管理页面查看资源信息和机审结果，以及对资源进行更换、删除操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/MqV5J_pnQTClIMth8gK4GQ/zh-cn_image_0000002729271677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CBE106C429EC48DC5BD19F75542E8BBDF54E4972CE9F08B4E303EDA1EE7BB34)

#### 定期维护说明

如果您的在玩页面长期没有更新，我们会进行下线操作。

#### 魔方创意

在玩编辑页面点击“前往创建”会打开魔方创意页面，魔方创意指导手册请参见[在玩服务魔方创意](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-creatives-ideas-0000001429732169)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/JC6RErZARkS3GlboVEkTeQ/zh-cn_image_0000002763185553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=00E8B1963AC1D57255717920FD8FD8057D337B950484C0B47389629D3A754F15)
