---
title: "应用内通话消息是继承UIAbility还是VoIPExtensionAbility"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-push-8
fileName: faqs-push-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 消息推送服务（Push Kit）"
updated: "2026-10-27 03:02:24"
---
# 应用内通话消息是继承UIAbility还是VoIPExtensionAbility

#### 问题现象

推送VoIP消息，客户端未收到消息，自助分析平台反馈分析：是否有且仅有一个Ability配置了“action.ohos.push.listener”。

#### 解决方案

[应用内通话消息](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-voip)的能力需要创建[UIAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability)负责处理应用内通话消息的主流程，而非[VoIPExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-voip-ability)。监听消息需要在此Ability中配置“action.ohos.push.listener”，应用有且只有一个Ability配置此Action。
