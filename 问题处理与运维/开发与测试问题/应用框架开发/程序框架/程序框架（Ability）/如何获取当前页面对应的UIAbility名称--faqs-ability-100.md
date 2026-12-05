---
title: "如何获取当前页面对应的UIAbility名称"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-100
fileName: faqs-ability-100
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:33"
---
# 如何获取当前页面对应的UIAbility名称

可以通过[bundleManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager)的getBundleInfoForSelf()接口获取当前应用的[AbilityInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-abilityinfo)信息，其中参数bundleFlags需要包含GET_BUNDLE_INFO_WITH_HAP_MODULE和GET_BUNDLE_INFO_WITH_ABILITY。AbilityInfo中包含当前应用的Ability名称、Bundle名称等信息。
