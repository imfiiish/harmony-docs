---
title: "配额管理节点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/quota-administration-0000002577941018
fileName: quota-administration-0000002577941018
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 工作流 > 工作流节点说明"
updated: "2026-11-02 09:09:50"
---
# 配额管理节点

配额管理节点用于对计数变量进行原子化赋值操作。支持对计数变量进行资源扣减、调用管控。

节点配置说明

| 配置 | 说明 |
| --- | --- |
| 设置变量 | 变量：待操作的计数变量； 设置值：操作步长，整型，可配置负数实现递减。 |
| 限额 | 配额的上限阈值，若赋值后超过此值，触发限额。 |
| 输出 | counterVariable: 计数变量在赋值操作后的新值。 errorMessage: 组件执行发生异常时返回的错误信息。 resultStatus: 表示组件执行结果的状态，取值为以下枚举之一： - success: 计数变量赋值成功； - quotas: 超出限额，此时计数变量值不变； - error: 组件执行异常，此时计数变量值不变。 |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/Wz0sWoabTNi1Nujb7-y-zg/zh-cn_image_0000002762821923.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=1057605566FD7DE1F8E54E47FF330742099097201440D3C1E787D529C7D4EEA8)
