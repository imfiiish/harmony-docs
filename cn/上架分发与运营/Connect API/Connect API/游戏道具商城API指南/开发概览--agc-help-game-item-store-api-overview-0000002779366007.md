---
title: "开发概览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-game-item-store-api-overview-0000002779366007
fileName: agc-help-game-item-store-api-overview-0000002779366007
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 游戏道具商城API指南"
updated: "2026-11-06 06:08:02"
---
# 开发概览

游戏道具商城是直接面向玩家的游戏虚拟商品直购平台，是以黏性型商品为核心的流量阵地，是应用内购买的增强。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/fExo_Xy0TT2nGkgKfpszjg/zh-cn_image_0000002323903856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=944334BB178C675AA642C8949A1A3D04214937E89A6835540AA5D754B583CADF)

1. 玩家在游戏中心/花瓣轻游点击“购买”，向华为服务器发起查询玩家区服角色信息请求，华为服务器封装玩家的各类参数向开发者提供的查询玩家区服角色接口发起查询玩家区服角色信息的请求。
2. 开发者接受请求，对接收到的请求参数进行处理，并校验签名。
3. 签名校验完成，根据校验结果返回玩家角色区服信息至客户端。
4. 客户端向华为服务器发起下单请求，华为服务器封装玩家的各类参数向开发者提供的下单接口发起下单的请求。
5. 开发者接受请求，对接收到的请求参数进行处理，并校验签名。
6. 签名校验完成，根据校验结果返回payload信息至客户端。
7. 玩家完成支付，客户端向IAP KIT发起校验支付信息请求。
8. IAP KIT向IAP 服务器发送支付下单的请求。
9. 客户端向玩家展示购买效果。
10. IAP服务器向开发者发送支付完成通知。
11. 开发者向IAP服务器发送验证订单请求。
12. IAP服务器向开发者返回订单验证结果。
13. 成功验证订单后，开发者发货，并向IAP服务器发送发货完成通知。

#### 准备工作

#### 获取游戏私钥和公钥

若在服务端对账号登录数据进行加签、验签，您需提前记录下游戏公钥和游戏私钥。

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/6Ovfsrx7ThCfzUSqbm3U9g/zh-cn_image_0000002770046084.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEBBAF2472FE03CBDE82E59427301CDBFBD943AA483F5E78AA13EFFC6586D3C4)，在筛选列表选择要查询信息的项目下的游戏。
2. 选择“开放能力配置 > 游戏服务”，记录下游戏公钥与游戏私钥。
  - 游戏公钥：RSA公钥，可验证华为游戏服务器的验签结果。
  - 游戏私钥：RSA私钥，可对登录数据进行加签，并传递给华为游戏服务器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/B-Fc3UYVR0-t5xGkh93MJw/zh-cn_image_0000002770205704.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=400733C3D5A598F337425F97DD7204D2042C5C61F3A6B1348E58AB953FB09311)

#### 开发指导

1. 在HarmonyOS 开发者中心配置商品和配置游戏道具。
2. 提供查询玩家区服角色接口和下单接口。
