---
title: "华为账号一键登录后是否可以与应用自身账号体系解绑"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-account-10
fileName: faqs-account-10
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 华为账号服务（Account Kit）"
updated: "2026-10-27 03:02:24"
---
# 华为账号一键登录后是否可以与应用自身账号体系解绑

#### 问题现象

应用集成[华为账号一键登录](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-phone-unionid-login)，会通过获取到的手机号码等与应用自身账号体系进行绑定。一键登录账号绑定之后，是否可以再解绑呢？

#### 解决方案

用户通过华为账号一键登录应用之后，开发者可以获取用户手机号，获取手机号后是否与应用自身账号体系进行绑定，是应用服务端自身实现逻辑，与华为账号一键登录没有关系，开发者可以自己控制账号绑定或解绑。
