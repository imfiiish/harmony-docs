---
title: "在应用中如何区分真机和模拟器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-running-faq-0004
fileName: app-running-faq-0004
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用运行 > 常见问题"
updated: "2026-10-27 03:15:20"
---
# 在应用中如何区分真机和模拟器

**Q：在调试应用代码时，如何判断当前运行的设备是真机还是模拟器？**

**A**：在应用中，使用[@ohos.deviceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-device-info)模块的productModel属性来区分真机和模拟器。模拟器上，productModel的值为emulator。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/qdPoBBETQjKnnnN_VaGCng/zh-cn_image_0000002802047223.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=482C861E6FBFC4BFF63483D549E910D69041474C734C22D537AD21AE575CEC4C)
