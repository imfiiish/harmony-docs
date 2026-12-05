---
title: "HarmonyOS APK应用和HarmonyOS应用在一键登录场景下的用户数据如何互通"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-faq-7
fileName: account-faq-7
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Account Kit（华为账号服务） > Account Kit常见问题"
updated: "2026-11-30 07:08:49"
---
# HarmonyOS APK应用和HarmonyOS应用在一键登录场景下的用户数据如何互通

终端设备从HarmonyOS 3.x/4.x（简称HarmonyOS）升级到HarmonyOS NEXT/5.0.x及之后版本（简称HarmonyOS NEXT）。

1. HarmonyOS APK应用使用OpenID关联用户数据时，将用户数据关系切换成UnionID，具体切换指导可以参考：[通过OpenID获取UnionID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-get-unionid)。
2. HarmonyOS APK应用使用UnionID关联用户数据时，在HarmonyOS NEXT/5.0.x上接入华为账号一键登录获取手机号后，应用需要同时将UnionID和手机号与用户信息进行关联，最终实现应用使用华为账号一键登录和手机号登录数据互通。详细流程可以参考：[用户场景设计](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-phone-unionid-login#用户场景设计)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/hKwjX7K-RcuSKNtJtnmEvw/zh-cn_image_0000002797992576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=C06878286B132ED80FCA7754DA0F1FC523BB5D9D684D1EEBCBCB9EBA252E93C1)
