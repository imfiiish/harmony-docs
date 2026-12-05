---
title: "开发概览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-overview-0000002772358070
fileName: agc-help-playing-api-overview-0000002772358070
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 在玩服务API指南"
updated: "2026-11-06 06:08:02"
---
# 开发概览

“在玩”主要提供游戏的战绩工具、攻略内容等服务。在玩服务API支持更新游戏中心客户端“在玩”页面的数据，例如游戏资源、玩家资产。

#### 更新游戏资源

您可以更新“在玩”页面中如下位置的游戏资源：

- 顶部游戏卡片及卡片详情页：
  - 卡片的背景图/卡片详情页的背景图均可以在HarmonyOS 开发者中心上传/更新，具体操作可参见上传/更新游戏卡片头图。
  - 卡片的其它图片及详情页的其它图片/视频可以请求上传/下架游戏资源接口进行更新，例如头像、勋章。
- “在玩”页面中专题活动的图片/视频可以通过魔方创意进行更新，具体操作可参见魔方创意创建/更新在玩组件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/Yl4wrMatQQO194E2fTP9Nw/zh-cn_image_0000002803797523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D337D190E54AE5A2FCCAEC68FEE25126764D76A3E954D68C241854B2C934B05)

#### 更新游戏概要信息

当玩家打开“游戏中心”客户端时，华为游戏服务器向开发者服务器请求[查询游戏概要信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-getgamesummaryinfo-0000002801597905)接口获取当前游戏概要信息，并在游戏卡片上进行更新。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/5b6siCiISr2723YEH6cCOQ/zh-cn_image_0000002774477812.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6B61AC0E26A1DD4BC0882D34E12548FF087BC9BDE511069FC3C20ADA5BB72B3)

#### 更新战绩标签及战绩数据

当玩家打开卡片详情页时，华为游戏服务器向开发者服务器请求[查询战绩筛选标签](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-getfiltertags-0000002772518038)和[分页查询玩家战绩](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-getmatchrecords-0000002801757823)接口分别获取战绩标签和战绩数据，并在“战绩”页签中进行更新。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/7Qmo5vYmReSM7vAsx1PKOw/zh-cn_image_0000002774317826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC85B3AC4D1E616635966788968F6D8A5D6B2249E72E896C1A871668602497FB)

#### 更新玩家资产

- 当玩家打开卡片详情页时，华为游戏服务器向开发者服务器请求查询资产概要接口获取玩家的资产概要，并在“资产”页签中进行更新。
- 当玩家进入资产详情页时，华为游戏服务器向开发者服务器请求查询资产明细接口获取玩家的资产明细，并在资产详情页进行更新。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/1dT-sA3hQFuLFsdmxLI0Ow/zh-cn_image_0000002803637613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C79C8FF608C862076831B988E719780B90787B3CDCBD8F7180127B180B24225)

#### 更新玩家基本信息

当玩家点击“绑定游戏号可查看战绩”时，华为游戏服务器向开发者服务器请求[批量查询玩家基本信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-playing-api-batchgetplayerinfo-0000002772518036)接口获取同一个游戏中的玩家信息，并在“选择游戏号”弹框中进行更新。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/33eyk3pDSXCpu6YvuS2K4Q/zh-cn_image_0000002803797525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=9562700FC3770143944CBB8F196E248F1DC2B0C1726E316B2110DAD33DB2E038)
