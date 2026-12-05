---
title: "在DevEco Studio无法开启热重载功能"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-plugin-hot-reload
fileName: faqs-plugin-hot-reload
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Plugin"
updated: "2026-11-27 07:14:55"
---
# 在DevEco Studio无法开启热重载功能

**问题现象：**

“选择运行/调试配置（Select Run/Debug Configuration）”菜单中选择 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/v-9Eo1i2SDGsUB8i3pzFEA/zh-cn_image_0000002825519561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB266353511CB48878FA4C0D81EAEB0648B275AAEB10CAC21E0470A689C0FC49) 标志的entry，按钮数量没有变化（热重载模式只会保留启动![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/7IOuCsY2RhuHxocclMG02w/zh-cn_image_0000002797159562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D800DD01C40248E53008C3DD99957F03CCA0CC70FFFBCE60B93012E607C5295)和停止![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/ylhoGYi0RkOTxyFEM_L6CQ/zh-cn_image_0000002796999622.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B50522EB3ECBCABD310E93319053B8D01F9197C57E749E8D23D16755F922E476)按钮）。

**可能原因：**

ASCF Plugin版本低于最低依赖版本要求。

**解决措施：**

请将ASCF Plugin版本升级至1.0.4.200以上，方法请参考：[自动升级ASCF Plugin](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-plugin#自动升级ascf-plugin)。
