---
title: "DevEco Testing设备识别问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/deveco-testing-faq-0002
fileName: deveco-testing-faq-0002
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 常见问题"
updated: "2026-10-27 03:15:28"
---
# DevEco Testing设备识别问题排查

**Q：设备已连接，为什么设备列表中未显示该设备？**

**A**：需满足以下条件，才能使用DevEco Testing识别设备并进行测试。

1. 设备系统版本为HarmonyOS 5.0及以上。
2. PC与本地设备通过USB连接，设备需进入设置-系统-开发者模式，开启开发者模式和USB调试权限。
3. 将DevEco Testing安装目录下的hdc路径配置至系统环境变量中。
4. 在CMD窗口中执行hdc list targets命令，可以识别到设备。

参考链接：[开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode)。
