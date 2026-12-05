---
title: "如何区分onPageHide的两种场景：应用退到后台，以及有新的页面打开"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-429
fileName: faqs-arkui-429
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 窗口管理"
updated: "2026-10-27 10:01:35"
---
# 如何区分onPageHide的两种场景：应用退到后台，以及有新的页面打开

**问题描述**

如何判断当前Page的onPageHide是由用户手动隐藏App进程到桌面引发的，还是用户打开新的页面遮盖住了当前Entry页面引发的？

**解决措施**

应用退到后台会触发UIAbility组件的[onBackground](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#onbackground)生命周期回调，而新的页面打开不会触发，可在Page的onPageHide回调中通过调用UIAbilityContext的getAbilityState()方法，结合onBackground触发状态进行综合判断。
