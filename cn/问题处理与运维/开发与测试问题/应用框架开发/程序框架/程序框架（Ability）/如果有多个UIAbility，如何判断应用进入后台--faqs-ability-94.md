---
title: "如果有多个UIAbility，如何判断应用进入后台"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-94
fileName: faqs-ability-94
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:33"
---
# 如果有多个UIAbility，如何判断应用进入后台

在多UIAbility情况下，只有当所有UIAbility均在后台时，应用才处于后台状态。

可以使用[ApplicationContext.on('abilityLifecycle')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextonabilitylifecycle)接口，该方法第一个参数为'abilityLifecycle'类型，表示应用内UIAbility的生命周期，第二个参数为一个回调函数，可以监听应用前后台切换状态。
