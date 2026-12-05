---
title: "Wallet Kit接口调用注意事项？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-faq-3
fileName: wallet-faq-3
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > Wallet Kit常见问题"
updated: "2026-11-30 07:08:18"
---
# Wallet Kit接口调用注意事项？

1. 请确保创建WalletPassClient时传入的context类型是否为UIAbilityContext，且为有效状态。Wallet Kit会使用调用方的context进行通信，如果context失效，则调用会失败。
2. 请确保调用Wallet Kit接口时应用处于前台，后台调用会被系统管控拦截，可能导致调用失败。
