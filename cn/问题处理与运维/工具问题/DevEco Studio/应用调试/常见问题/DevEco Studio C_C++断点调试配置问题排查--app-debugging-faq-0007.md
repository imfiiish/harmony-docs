---
title: "DevEco Studio C/C++断点调试配置问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-debugging-faq-0007
fileName: app-debugging-faq-0007
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试 > 常见问题"
updated: "2026-10-27 03:15:22"
---
# DevEco Studio C/C++断点调试配置问题排查

**Q：在DevEco Studio上的C/C++代码处打断点，调试运行时断点不生效。**

**A**：DevEco Studio进行ArkTS/JS + Native混合调试时需要配置DevEco Studio的调试模式。选择配置项：Run/Debug Configurations > Debugger > Dual(ArkTS/JS + Native)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/7sXQ38ZlQfqz0lNfxkpvZA/zh-cn_image_0000002800299111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C78309CB36671DD49BF1658E7BDDC15530CAD0E69858C6019D7180506194CCD5)
