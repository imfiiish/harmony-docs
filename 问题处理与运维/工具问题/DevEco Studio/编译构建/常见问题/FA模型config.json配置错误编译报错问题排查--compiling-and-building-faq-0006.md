---
title: "FA模型config.json配置错误编译报错问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0006
fileName: compiling-and-building-faq-0006
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:21"
---
# FA模型config.json配置错误编译报错问题排查

**Q：编译报错“Failed to obtain the module type.”如何解决？**

**A**：错误描述：未找到指定的模块类型。

可能原因：在FA模型中，config.json文件中的module/distro/moduleType字段缺失或配置错误。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/swafKztiR8mub1Vv0ss6Tw/zh-cn_image_0000002793773235.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1EDF3CB672CB047A3170654C98930AB46C74307F6F219C4417CDBD34E393BEB)

解决措施：确保在FA模型的config.json文件中，module/distro/moduleType字段存在且配置正确。
