---
title: "点击服务卡片如何跳转至指定的页面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-form-1
fileName: faqs-form-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 卡片开发（Form）"
updated: "2026-10-27 03:20:21"
---
# 点击服务卡片如何跳转至指定的页面

配置卡片事件，指定目标UIAbility进行跳转。

- 如果应用不在后台，可以在目标UIAbility的onWindowStageCreate()中调用loadContent加载指定的页面。
- 如果应用已在后台，可在目标UIAbility的onNewWant()中调用loadContent加载指定页面。

**参考链接**

[启动UIAbility的指定页面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-intra-device-interaction#启动uiability的指定页面)
