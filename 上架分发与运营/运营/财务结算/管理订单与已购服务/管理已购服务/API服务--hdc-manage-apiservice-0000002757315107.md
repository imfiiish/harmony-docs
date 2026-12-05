---
title: "API服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/hdc-manage-apiservice-0000002757315107
fileName: hdc-manage-apiservice-0000002757315107
lang: cn
section: "上架分发与运营 > 运营 > 财务结算 > 管理订单与已购服务 > 管理已购服务"
updated: "2026-10-09 13:46:44"
---
# API服务

购买API服务后，您可以参考服务详情页的API文档调用API。在API调用次数配额即将用尽时，您还可以再次购买服务。

#### 查看

购买API服务成功后，您可以在已购服务列表筛选出API服务进行管理。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“财务结算 > 费用 > 订单管理”，进入“已购服务”页签。
3. 选择“交付方式”为“API服务”进行筛选。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/LOx0p0M3QoKx5tCFJPSLQw/zh-cn_image_0000002759459561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3179DCDCDFCA4AF12B24B61F2BE26021C42CBA224778B475D7076040CC8E515)
  已购服务列表中的API服务订单的各状态含义如下。
  | 状态 | 含义 |
  | --- | --- |
  | 开通中 | 已购买但还未开通成功的订单。 |
  | 开通失败 | 已购买但是开通失败的订单，对于此状态订单您可以[重试开通](#section19674629182014)。 |
  | 已开通 | 已购买并开通成功的服务订单，您可以通过查看API文档使用服务，同时您还可以选择[变更规格](#section72710185512)和[续费](#section1996341183412)等操作。 说明： 当您执行变更规格或续费等操作失败后，订单状态会分别变为“已开通（变更规格失败）”和“已开通（续费失败）”等。 |
  | 已过期 | 已购买开通但已过期的服务订单，您可以根据套餐类型选择[续费](#section1996341183412)或[再次购买](#section193682034763)服务。 说明： 当您再次购买或续费等失败后，订单状态会分别变为“已过期（再次购买失败）”和“已过期（续费失败）”。 |
4. 点击API服务订单右侧“详情”，可查看服务基本信息、资源配额及相关订单。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/KXinBXAzSsWUavsYR05cZQ/zh-cn_image_0000002757235265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=70A28F46B96AA248DC421933C23EABB71ABA0FA8CD8C877FFDA56205E34606FB)

#### 使用API服务

您可以通过调用API或集成SDK的方式使用API服务，从而获取API服务商提供的数据或资源。

1. 进入已购服务列表，点击“已开通”服务订单右侧“详情”。
2. 进入服务详情页，点击右上角“查看API文档”，进入API文档。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/DpP5cpf4SIeJ4MNmg0UpOA/zh-cn_image_0000002757315169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=51A1B056E1FB9742976FB41EF8C5CF9EB297255425C05A9E1E5FB3AAF224289C)
3. 查看API文档，并使用获取的访问Token调用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/NdHSAr6tTYG-E73aEqQZwQ/zh-cn_image_0000002727755438.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=416AC3A3A06A7B8E4B6BEC1A3D31ABA21655040D59887DADFA48B155EC5401F4)
  - 通过集成SDK方式使用API服务前需要下载SDK后配合指导文档使用。
  - 如果服务商提供了API管理台，服务详情页右上角会展示“去管理”，点击跳转后可管理API服务。

#### 续费及再次购买

#### 续费

当您购买了包周期API服务且服务订单处于“已开通”或“已过期”状态时，如果想延长服务使用时间，您可以进行续费操作。续费方式如下：

1. 在已购服务列表筛选出状态为“已开通”或“已过期”的API服务订单，点击操作列的“详情”。
  如续费失败，您可以点击右侧“详情”，在详情页点击“重试通知”；若重试仍不成功，您可以点击“反馈问题”反馈。
2. 进入服务详情页，点击右上角“续费”。
3. 进入服务商品详情页，选择合适的套餐及规格等后进行再次购买。
  当您的API服务配额即将到期或已经到期时，HarmonyOS 开发者中心会以邮件、消息或短信的方式通知您，您可以在收到通知后续费。

#### 再次购买

当您购买了包周期API服务且服务订单处于“已开通”或“已过期”两种状态时，您可以选择再次购买服务。购买方式如下：

1. 在已购服务列表筛选出状态为“已开通”或“已过期”的API服务订单，点击操作列的“详情”。
  如再次购买失败，您可以点击右侧“详情”，在详情页点击“重试通知”；若重试仍不成功，您可以点击“反馈问题”反馈。
2. 进入服务详情页，点击右上角“购买资源包”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/cWMLnxcBSYW6BfQTqRk5XA/zh-cn_image_0000002727595584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C6C0EFC28611FFB282868032457D195ADDDB4D4ABBFCB02C90B1F9A6B1227C8)
3. 在服务商品详情页，选择合适的套餐及规格等后进行再次购买。
  当您的API服务配额即将到期或已经到期时，HarmonyOS 开发者中心会以邮件、消息或短信的方式通知您，您可以在收到通知后再次购买。

#### 变更规格

当您已购买的API服务的规格已经不能满足您的使用需求，您可以选择变更服务规格。

- 只有购买了正式服务且该服务支持规格变更的情况下，您才可以变更服务规格。
- 变更规格失败时，您可以点击右侧“详情”，在详情页点击“重试通知”；若重试仍不成功，您可以点击“反馈问题”反馈。

1. 在已购服务列表，点击“已开通”服务订单右侧“详情”。
2. 进入服务详情页，点击右上角“变更规格”。
3. 在服务商品详情页，变更商品规格后再次购买。
  - 当您由价格较高规格套餐更换为价格较低规格套餐时，不会退还差价。
  - 当您由价格较低规格套餐更换为价格较高规格套餐时，应该补充支付的价格为：
    [（当前规格套餐价格-原规格套餐价格）*（当前周期剩余天数/当前周期总天数+剩余周期数）]*折扣-代金券金额。

#### 重试开通

当您购买服务成功但服务却开通失败时，您可以进入已购服务列表，点击状态为“开通失败”服务订单右侧的“详情”，点击顶部提示中的“重试开通”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/rFWrEGwHT8iilTO17RfgiA/zh-cn_image_0000002757235271.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=097538CBBF4A864D7F014F45F35910E5E6084AB13BE767778934614357E5A553)

点击后订单状态将会变为“开通中”，直到HarmonyOS 开发者中心返回并刷新重试开通结果。如若您多次重试开通后仍失败，您也可以点击订单状态右侧“问题反馈”，填写问题详情并提交后等待运维人员处理。

您反馈的开通失败问题将在1个工作日内在“我的消息”得到回复，请及时关注。
