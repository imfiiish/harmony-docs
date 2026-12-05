---
title: "设置支付服务端回调"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-enable-iap-kit-0000002318054648
fileName: games-quickgame-enable-iap-kit-0000002318054648
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > HarmonyOS 开发者中心准备"
updated: "2026-10-26 08:58:23"
---
# 设置支付服务端回调

若您的游戏对安全性要求比较高，可以不使用客户端数据，直接通过服务端向华为支付服务器发起校验请求，进一步确认订单的准确性。

#### 配置回调地址

1. 登录HarmonyOS 开发者中心，进入应用管理页面，在左上角筛选需要查询信息的快游戏。
2. 选择“盈利 > 应用内支付服务 > 配置”，在“应用配置”页面打开“订单/订阅关键事件通知”开关，在弹出“开启订单/订阅关键事件通知”的窗口中填写信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Pe6pKtE0QNiIYF5dzeG_Eg/zh-cn_image_0000002399803489.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DEB4100EAD603DA96D65011D9EF2DC527540DA68DE97662888B94CDC5F3AB51)
  | 信息项 | 说明 |
  | --- | --- |
  | 通知服务版本 | 请选择**V2**版本的关键事件通知类别。 |
  | 通知接收地址 | 华为应用内支付服务器将发送此接收地址告知V2版本的关键事件，将作为[关键事件通知V2版本](https://developer.huawei.com/consumer/cn/doc/HMSCore-References/api-notifications-about-subscription-events-v2-0000001385268541#section1943932814710)的接口URL。请填写具备商业域名机构颁发证书的**HTTPS**地址。 说明： 建议所有的关键事件均配置在同一个接收地址，以便更好、更及时地为玩家提供服务。 |
3. 成功配置回调地址后，通知版本和接收地址均会展示在下方。您可以点击“编辑”修改通知内容。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/JPDc-CH3R5aV3-eUU--OIQ/zh-cn_image_0000002366163696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=659B71BC464D9E9A7C05205BB7B7C1D4B0308D13E4326DD6C003A510432E52E5)

#### 选择签名算法

请根据实际情况指定

关键事件通知版本v2

请求体中的签名算法：

- 关闭状态：默认状态，签名推荐使用SHA256WithRSA算法。
- 打开状态：签名使用SHA256WithRSA/PSS算法。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/wBn0OXSWQDaKEvR7cIs8nA/zh-cn_image_0000002399683589.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=90D7551B357FB38B43347C020FAEB76744F311D1310CE0574401B8CA5532C132)
