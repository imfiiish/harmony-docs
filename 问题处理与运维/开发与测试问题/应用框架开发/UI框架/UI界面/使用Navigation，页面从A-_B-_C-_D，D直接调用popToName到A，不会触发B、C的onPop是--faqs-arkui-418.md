---
title: "使用Navigation，页面从A->B->C->D，D直接调用popToName到A，不会触发B、C的onPop是什么原因"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-418
fileName: faqs-arkui-418
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# 使用Navigation，页面从A->B->C->D，D直接调用popToName到A，不会触发B、C的onPop是什么原因

**问题描述**

页面从A->B->C->D，D直接调用popToName到A，会不会触发B、C的onPop。

**解决措施**

- 仅按push的反序返回时会触发onPop。以A->B->C->D为例，仅如下的pop操作会触发对应页面的onPop回调：D->C，C->B，B->A，popToName属于跨级返回，会跳过中间页面栈而不触发其生命周期回调，这与逐级pop的机制不同。
- 自API15起，推荐开发者使用onResult处理返回场景的路由参数。
