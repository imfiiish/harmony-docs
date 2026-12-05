---
title: "兼容性建议和原则"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-game-item-store-api-recommendations-0000002770318102
fileName: agc-help-game-item-store-api-recommendations-0000002770318102
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 游戏道具商城API指南 > 开发帮助"
updated: "2026-11-02 12:38:02"
---
# 兼容性建议和原则

随业务发展，本接口可能增加新参数、删除已有参数或修改已有参数，可能引起兼容性问题。为避免该影响，特增加建议和原则。

#### 原则

在本接口有参数改变、增加、删除时，签名将以接口实际发送的全部（除sign）参数按[玩家区服角色查询接口](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-game-item-store-api-getplayerroles-0000002749806816#ZH-CN_TOPIC_0000002764134898)和[下单接口](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-game-item-store-api-orders-0000002749646940#ZH-CN_TOPIC_0000002763975206)描述的方式生成待签名串，之后使用游戏服务私钥完成签名。

#### 建议

1. 开发者的回调通知接口实现时，建议取出请求中所有出现的参数，除sign参数外，按玩家区服角色查询接口和下单接口要求生产待签名串，之后使用自己的公钥完成验签。
2. 开发者回调接口实现过程中，要优先响应接口，避免超时。
3. 开发者在回调接口实现逻辑中，在验签完成前，要避免修改任何接口传递的参数，包括特殊字符过滤等。
4. 本接口的编码为UTF-8，请开发者注意各自项目配置或基础代码中对http请求的编码处理。如果项目中基础的编码不是UTF-8，以Spring为例，建议通过给指定url设置UTF-8编码解决，比如：
  ```
  <filter>
  <filter-name>spring filter</filter-name>
  <filter-class>
  org.springframework.web.filter.CharacterEncodingFilter
  </filter-class>
  <init-param>
  <param-name>encoding</param-name>
  <param-value>utf-8</param-value>
  </init-param>
  </filter>
  <filter-mapping>
  <filter-name>spring filter</filter-name>
  <url-pattern>/Callback.do</url-pattern>
  </filter-mapping>
  ```
