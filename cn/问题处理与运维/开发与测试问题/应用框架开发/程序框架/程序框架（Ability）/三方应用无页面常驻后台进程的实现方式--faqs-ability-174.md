---
title: "三方应用无页面常驻后台进程的实现方式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-174
fileName: faqs-ability-174
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:51"
---
# 三方应用无页面常驻后台进程的实现方式

#### 问题现象

在HarmonyOS中，三方应用是否只能创建带前台页面的应用，无法创建不带页面的常驻后台进程？

#### 解决方案

三方应用当前无法创建完全无前台页面的纯后台应用。如果业务场景需要后台服务能力，建议在拥有前台UI的基础上合理使用后台任务机制来实现需求。从API version 20开始，支持开发者使用[AppServiceExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-service-extension-ability)组件，为应用提供后台服务能力，其他三方应用可通过启动或连接该组件获取相应的服务。
