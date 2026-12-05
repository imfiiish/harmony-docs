---
title: "Agent数字商品支付服务介绍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/service-introduction-0000002735939532
fileName: service-introduction-0000002735939532
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 云A2A模式Agent > 能力介绍 > 数字商品支付服务配置以及使用指导"
updated: "2026-11-02 09:09:29"
---
# Agent数字商品支付服务介绍

#### 1. 概述

如果您的Agent内提供需要付费使用的数字商品或服务，如虚拟点卡、游戏道具、游戏货币、各种无时限和有时限的会员权益（视频/音乐会员）等，可以集成“智能体数字商品支付服务”实现用户付费和权益发放的商业闭环。

#### 2. 消费者支付服务使用介绍

在小艺app里面，打开Agent的右上角【更多】按钮，点击【权益记录】即可查看已生效或已失效的套餐，点击【购买套餐】，弹出商品购买界面，用户可根据自己需要选择合适的套餐购买。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/smDBQZoST_yyDBekiIZhlA/zh-cn_image_0000002777917223.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3E9C32A5B87511F1D194B7876F287B9E38E21E47893B7D8344AA1C122EF195D)

#### 3. 以下示例是A2A模式下数字商品支付流程图

图中交互接口可参考[发起会话](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/message-stream-0000002763022677)、[订单通知接口](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/order-notification-0000002735939534)、[权益查询接口](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/privilege-query-0000002735779658)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/-UOI2TlMSMSgNhmwXkY8rg/zh-cn_image_0000002765299261.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=79D73A36918FCF191A40DAE2B8DA2AE4D38DD473C673379F400102BC30E3BCC4)
