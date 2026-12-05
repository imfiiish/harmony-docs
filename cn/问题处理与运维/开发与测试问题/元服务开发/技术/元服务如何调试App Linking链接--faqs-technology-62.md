---
title: "元服务如何调试App Linking链接"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-62
fileName: faqs-technology-62
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:27"
---
# 元服务如何调试App Linking链接

#### 问题现象

在HarmonyOS 开发者中心配置元服务App Linking链接后，如何验证App Linking链接能否正确打开元服务？

#### 解决方案

1. 配置元服务链接：作为目标方提供App Linking跳转能力时，您的账号需要是企业开发者账号，且已开通了App Linking服务。具体配置步骤参考创建元服务链接。
2. 将配置的元服务链接点击发布，使其处于“已生效”状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/pSjXAi8mRmWMZP8e6U7IHA/zh-cn_image_0000002628398484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB1E3FFD73A4382D2F5A5642FA632C5EAF89B8E8DAAE2A7B7927854134AB34A1)
  App Linking链接状态处于“已生效”时，暂不支持删除。
3. 将对应元服务部署安装到测试真机上。
4. 将配置的元服务链接生成二维码，通过扫码查看是否可以正确跳转该元服务；或者将配置的链接复制到备忘录中，在备忘录中点击链接查看是否可打开元服务。
