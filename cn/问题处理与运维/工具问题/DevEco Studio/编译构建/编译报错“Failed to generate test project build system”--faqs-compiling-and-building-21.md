---
title: "编译报错“Failed to generate test project build system”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-21
fileName: faqs-compiling-and-building-21
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:14:51"
---
# 编译报错“Failed to generate test project build system”

**问题现象**

执行多模块Native模块构建时，出现“Failed to generate test project build system.”错误信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/NOexis7LTl-GgwfG-8ttzw/zh-cn_image_0000002624638396.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=A01FBBC7251D787819A1AFA6F683085E4494118CEB75DA23717D81909311E8D4)

**解决措施**

请删除报错模块下的.cxx文件夹，然后选中需要构建的模块，执行Make Module {moduleName}完成单独构建。注意：此方案需避免多模块并行构建。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/BvOqyucfRCSc8xDR12eEpA/zh-cn_image_0000002654837805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA177C2C34C6363A419053F954883BAEBD60967C4520723218C7761323B6BF67)
