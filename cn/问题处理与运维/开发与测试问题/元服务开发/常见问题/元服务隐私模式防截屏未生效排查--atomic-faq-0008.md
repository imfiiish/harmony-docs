---
title: "元服务隐私模式防截屏未生效排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/atomic-faq-0008
fileName: atomic-faq-0008
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 常见问题"
updated: "2026-10-27 03:14:23"
---
# 元服务隐私模式防截屏未生效排查

**Q：元服务使用window.setWindowPrivacyMode(true)设置窗口为隐私模式未生效，依然可以截屏，如下图：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/ogKJrORHT9CrT-jvQ2jmmg/zh-cn_image_0000002802134195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121451Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A0E8C6FDD4FE143DE9C1C6000CC552E5AFA693190707483006EB15BF4051F53)

**A**：setWindowPrivacyMode需要权限[ohos.permission.PRIVACY_WINDOW](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionprivacy_window)，[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)中没有添加此权限会导致窗口隐私模式不生效，需要在module.json5配置文件的requestPermissions标签中声明ohos.permission.PRIVACY_WINDOW权限。
