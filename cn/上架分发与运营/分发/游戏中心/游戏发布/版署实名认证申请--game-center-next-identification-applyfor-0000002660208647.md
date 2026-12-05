---
title: "版署实名认证申请"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-identification-applyfor-0000002660208647
fileName: game-center-next-identification-applyfor-0000002660208647
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏发布"
updated: "2026-10-14 08:50:10"
---
# 版署实名认证申请

按照国家新闻出版署《关于开展网络游戏防沉迷实名认证系统接口对接工作的通知》，各游戏出版运营企业均须在2021年6月1日前完成国家新闻出版署的实名认证系统的接入。

为落实您和华为游戏中心联运的游戏执行通知要求，您需要完成如下2步才能完成国家新闻出版署实名认证系统的接入：

1. 向当地新闻出版局申请接入网络游戏防沉迷实名认证系统，并获取“bizID（游戏核准（备案）识别码）”。
2. 在华为HarmonyOS 开发者中心提交bizID信息，并通过华为运营人员的审核。

华为游戏服务提供了华为账号登录时的实名认证功能，完成上述2步后，您的游戏将自动对接国家新闻出版署的实名认证系统并开启强制实名认证，无需您进行额外的开发。

#### 前提条件

在华为HarmonyOS 开发者中心提交bizID信息的前提条件如下：

- 您已在网络游戏防沉迷实名认证系统上勾选“实名认证”和“数据上报”权限，填写渠道商名称为“华为软件技术有限公司”，并获取“bizID（游戏核准（备案）识别码）”，bizID为6-14位的整数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/Yw6C1Za3RCy2Eu6cldV6yA/zh-cn_image_0000002764121364.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E241A44236F1AFFDA8D7644C8A874C9A970097E67AFB678EA64AFFD8A56D38A2)

- 您的游戏处于“准备提交”状态，且已配置应用分类。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/DZ77VmbiQE6uIYitb-2Bjg/zh-cn_image_0000002763961446.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C235BDB3C449094856F6DABCCDC9891CF083634510E2D7E99C405C122058AA4)

#### 操作步骤

在华为HarmonyOS 开发者中心提交bizID信息的操作步骤如下：

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/uuxugsk_RdO69V4S5_7KzA/zh-cn_image_0000002793440191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0DA403074B47A58B277E2D4DE5460557CF296BA7CA257CCD2F5BC6105EFEF39)，在筛选列表选择需要申请版署实名认证的游戏。选择“推广运营 > 产品运营 > 版署实名认证申请”，在页面右侧点击“创建申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/d6UT8COkR9i1R_PcgXSsIw/zh-cn_image_0000002793359999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=B48D8C2E8AED9B1AD294A93E04A58ECCB5007B6EF60D70CB9882EB5D267E0369)
2. 在“创建申请”窗口中根据提示填写信息，完成后点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/i7Q92yqvQIezblXOj5iBtA/zh-cn_image_0000002764121366.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=935EC731E8514E33B8913AE173D93EA845741EF359AC39B9CBB48FD814E2A419)
  | 配置项 | 说明 |
  | --- | --- |
  | 版署实名认证 | 填写6~14位整数的游戏核准（备案）识别码bizID。 说明： 若输入小于6位或15到20位的数字，或输入非数字的字符，界面会提示bizID可能错误，但不影响提交申请。若输入超过20位的字符，则无法提交。 |
  | 是否开启试玩 | 根据国家出版署规定不能以任何形式给未成年人提供游戏，所以该配置项目前已**不生效**。 |
3. 提交成功后进入运营审核流程。您可以在申请列表查看审核状态和审核意见。
  审批通过后可以再次创建申请，但是前一次审批通过的实名认证申请会被新的申请替换。若当前有正在审批的申请，则无法再次创建申请。
  游戏在HarmonyOS 开发者中心提交上架前，您需要提交版署实名认证申请并通过审核，否则该游戏的上架申请可能会被驳回。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/aQOrxBgLQL69mKfCAGQkqg/zh-cn_image_0000002763961448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=74534CCE3C7F4FFCF78BC978F311B3E46162BE135CDAC6A42A133DAE2F96C7AD)
