---
title: "网页在HarmonyOS PC上的华为浏览器中无法打开如何处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-175
fileName: faqs-arkweb-175
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:40"
---
# 网页在HarmonyOS PC上的华为浏览器中无法打开如何处理

#### 问题现象

在HarmonyOS操作系统的PC上使用华为浏览器存在部分网页无法打开的场景，应该如何处理？

#### 解决方案

出现该问题的原因是该网页对应的代码没有适配HarmonyOS的UA，解决方案有两种：

- 方案一：打开网页-->点开右上角四个点-->点击菜单栏的浏览器UA标识-->点击电脑版。
- 方案二：修改网站的代码，适配HarmonyOS的UA，具体可参考文档。
