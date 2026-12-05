---
title: "Pocket2和PuraX机型进行UI适配，怎么区分"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-56
fileName: faq-basics-service-kit-56
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:27"
---
# Pocket2和PuraX机型进行UI适配，怎么区分

#### 问题现象

Pocket2和PuraX机型进行UI适配，请问怎么区分这两个机型？

#### 解决方案

Pocket2和PuraX机型在展开态时都是横向断点sm，纵向断点lg，无法通过断点区分。可根据当前机型来判断，通过[设备信息](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-device-info)的marketName字段获取外部产品系列名称。
