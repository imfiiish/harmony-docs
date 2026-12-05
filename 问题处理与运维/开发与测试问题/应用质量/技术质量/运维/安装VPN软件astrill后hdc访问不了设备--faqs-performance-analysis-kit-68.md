---
title: "安装VPN软件astrill后hdc访问不了设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-68
fileName: faqs-performance-analysis-kit-68
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:20:03"
---
# 安装VPN软件astrill后hdc访问不了设备

**问题现象**

hdc访问不了设备。hdc list targets -v出现unknown状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/xZewRLYbQ_SFU2zl3-8YqQ/zh-cn_image_0000002624476474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=E73DDFCC0F2BB18D7272EF84833B362EDD23C22A6C1B22E4E7989441B42DBAEA)

查看hdc.log日志

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/6AKBI2KNQDy2N-zOY5rxEA/zh-cn_image_0000002654795835.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=52C3B448ED02007367DF4ACBC3283D2D141968A2BFC6311E8D09555B78CC47F3)

**可能原因**

系统兼容问题。在win10上安装vpn工具astrill后，会导致出现这样问题。

**解决措施**

- 当前版本hdc建议卸载掉vpn软件，注意不是停掉vpn，而是卸载vpn。
- 参考hdc版本配套表升级最新版本后重试。
