---
title: "下架应用/元服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-remove-0000002274058145
fileName: agc-help-maintain-remove-0000002274058145
lang: cn
section: "上架分发与运营 > 上架 > 维护应用"
updated: "2026-10-09 13:45:44"
---
# 下架应用/元服务

如果您当前在架的应用版本存在问题需要下架，或是不想再上架当前应用，您可以申请从华为应用市场下架该应用。应用下架后，用户将无法从华为应用市场搜索到该应用，此时应用会进入草稿状态。如果您想重新上架应用，可以直接在此草稿状态的应用版本基础上编辑、修改，然后重新发布。

下架应用仍会占据包名，只有[删除应用/元服务](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-delete-0000002271413701)才会释放包名。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/f7amMu1ESYmPAneZhrim4Q/zh-cn_image_0000002719089168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=12F6B6A56D14C89D15163F5DAF21EBA2A6C678D8BF778C2A6D464416CB04E67D)

#### 前提条件

您想要下架的应用版本在HarmonyOS 开发者中心中为在架状态，其他状态下的应用版本不支持下架操作。

#### 提交下架申请

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中筛选您的应用。
3. 左侧菜单栏选择“分发 > 应用上架 > 版本信息”。
4. 点击待下架的版本，进入版本信息页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/qiG6vglrRMOh7ngffVLoig/zh-cn_image_0000002765468935.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D290C50983C9CFC3203EBF313DCF9973F70203B4E312469A02DDE8E90D8BF8CC)
5. 点击右上角的“申请下架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/FlQbSQS2SfCg9LYuA2nBeQ/zh-cn_image_0000002735949496.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=844630AE958F2DE670DD8BF3793728173317FE13B21F0928A201C5FFDBD1A021)
6. 在弹出对话框中填写下架原因、备注（可选）后，点击“确认”。
  - 分阶段发布（7天内自动更新）版本
    下架分阶段发布（7天内自动更新）版本的申请审核通过后，将无任何在架版本供用户下载，请您谨慎操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/3jQEd9h8TlO2957LqUMVOQ/zh-cn_image_0000002718929238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB0F2254FC1CF5E2804A2E5EF08E23F0003B654C9EDF945F6C63824F7B26777F)
  - 非分阶段发布（7天内自动更新）版本
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/I562c4f1Tg2z5AFNOdR6uw/zh-cn_image_0000002719089180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=E05D643FC19E4D80C7ED686BE3BCF41E2F8D65027C6A11E80CD8B6B2599C9EE5)
7. 针对游戏应用，点击“申请下架”后，在弹出对话框中填写下架原因，并选择是否停服。
  - 如果“是否停服”参数您选择“否”，请输入客服联系方式以及不停服原因，点击“确认”完成游戏下架申请。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/5oC0tx-YRJedv6UE4fvpUA/zh-cn_image_0000002765483585.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FED8F4515EAE3668062BD0A368FB8AE2233607A6DAE39D9A6BEF0A0EB7A1B7A)
  - 如果“是否停服”参数您选择“是”，请填写下方相关信息，包括关闭服务器时间、发布停服公告时间等。填写完成后，点击“确认”完成游戏下架申请。
    当游戏停服时，为保证用户体验，请：
    1. 在游戏关服前至少60天发布停服公告通知玩家，并同时申请游戏下架；
    2. 在游戏关服前至少30天关闭充值，为玩家预留消耗充值的时间；
    3. 关闭注册时间必须早于关闭服务器时间；
    4. 用户补偿策略仅支持：
    - 道具转移：仅支持贵公司旗下其他当前华为在架游戏（需提供具体可选游戏名称）和具体转移策略。
    - 游戏内补偿：具体礼包内容或道具名称/数量。
    - 退款：需提供具体退款方式和策略。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/KLPF7Bj_StizEGZhnG5x7g/zh-cn_image_0000002738186512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=06D6D2C9CB37B97AB4A852C7215C9825652086819DB98EB88C553A058E8D16BD)
8. 应用下架申请提交成功后，应用状态更新为“下架处理中”，华为方会在提交审核后的1-2个工作日内处理。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/mMm7z4VNQEuxr5e7UYsr8A/zh-cn_image_0000002765309919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C6CDB7CB56D8615D33340FA3E6524FD3BD2DD4B993FF09DD75D369BDA09D398)
  审核通过后，应用状态将变为“被开发者下架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/AXEAFbQZQ7WMxD5DpzbVig/zh-cn_image_0000002765469813.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F1ECF1594C77C6F6E7A11C8A13E5DAACAFA0A6620971C2D8BE65ED7CB99E44E)

在下架申请审核通过前，您还可以执行“催审”或“撤销下架申请”操作。

#### 催审

1. 在版本信息页面，点击右上方的“催审”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/w1IAHL9pQL6zmXW0pxj2Sg/zh-cn_image_0000002735950368.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=0965C926CCFF5B72117945F1C8C8BF0762B7C483D0EA8BAF1E2CB3378518860A)

1. 在弹出对话框中，点击“确认”。

#### 撤销下架申请

1. 在版本信息页面，点击右上方的“撤销下架申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/SeJu2MSFSWWTk06cg7rCeQ/zh-cn_image_0000002735790476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=188AB642E7B6684932CF5036AA061FB6DE311D454D074613C5EB93EBD7B396BD)
2. 在弹出对话框中，点击“确认”。

#### 重新上架应用

若您想重新上架已下架的应用，您可以在填写应用信息和版本信息后，点击“提交审核”申请重新上架应用。待审核通过后，应用将重新上架。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/7fZcaLC0T3W_ooKct_r9zw/zh-cn_image_0000002765309923.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D1B92EAC14E58A12CFF5E1CB506E176FC8032E0B9EFF598D62F4ACF90802790)

#### 撤销待上架应用

若您的应用已经通过审核，但未到指定上架时间，此时应用处于“待上架”状态。您不想再上架该应用，您可以点击“撤销上架”，撤销上架操作不需要人工审核。

1. 在版本信息页面，点击右上方的“撤销上架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/M2F-UsmZRB2e32b2hjwHBg/zh-cn_image_0000002765472271.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D24A958C9CB5ACC9A5EC44E94DBDF1B5B506EC8E9C6BA66FA741DCE69427FBD)
2. 在弹出对话框中，点击“确认”。
  如果撤销上架的应用再次申请上架，需要重新提交审核，请确认后再进行撤销操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/eNXZGftSTPGwY3sOqYURsA/zh-cn_image_0000002719089154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=457F2CEB0336D26AD4D3349306C790E1D9251C21FB55FE2A0C9DD399579DE48B)
3. 撤销上架操作提交成功后，应用状态更新为“已撤销上架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Tv3-HqQOTA225Zob5qGupQ/zh-cn_image_0000002765473189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=9570A8BA1570D908205021AEA169462479102E23F89C1486526FDF19403D3242)

#### 重新上架已撤销上架应用

应用撤销上架后，会进入“已撤销上架”状态。您可以直接在此应用版本基础上编辑、修改，然后点击“提交审核”申请重新上架应用。待审核通过后，应用将重新上架。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/pTPXwOL6SsCLdJx1Ch75dQ/zh-cn_image_0000002735953738.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=A07F5D52F0D3B30D13F354182832CE89451467151965F54B238A875D09C63084)
