---
title: "http模块证书验证的逻辑是什么"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-74
fileName: faqs-network-74
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:27"
---
# http模块证书验证的逻辑是什么

http模块进行证书验证时，默认使用系统CA证书进行单向认证。当开发者设置参数caPath时，将优先使用指定的CA证书进行认证，若失败则使用系统默认CA证书认证。两者只要有一个认证通过，则证书验证成功。
