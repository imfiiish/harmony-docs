---
title: "代码索引（clangd）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-clangd
fileName: ide-clangd
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑"
updated: "2026-11-28 01:33:29"
---
# 代码索引（clangd）

在打开C/C++大工程时，代码索引耗时较长，且持续占用CPU和内存，开发者通常需要等待一段时间才能进入编码状态，影响开发效率。

从26.0.0版本开始，DevEco Studio支持切换C/C++代码索引模式，满足不同工程规模和开发需求。代码索引模式包括无索引（No index）、轻量化索引（Lightweight index）、全量索引（Full index），默认为全量索引。

- 无索引：无需依赖clangd后台索引，资源占用最小化，加载速度相对最快。该索引模式会影响代码跳转、代码引用查找、代码重命名和Safe Delete等功能。
- 轻量化索引：聚焦核心符号，构建精简索引，减少索引时长，索引效率较高。该索引模式会影响template<>相关场景下的代码跳转、代码引用查找、代码重命名和Safe Delete等功能。
- 全量索引：构建全局符号索引，索引时长较长和资源开销较高，实现精准高效的语言服务。

该配置对当前工程持续生效。

点击菜单栏**File****>** **Settings（macOS为DevEco Studio > Preferences/Settings）****>** **Advanced Settings** **>** **Clangd**，进行索引模式切换。切换索引模式后，需要重启DevEco Studio。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/aH2oWSkcQ4yORiQdGd_iaQ/zh-cn_image_0000002793022866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFE69AB7391000F214EEBAB6456B67328C8D55B3C1F49D6FE577CDC00AE00679)

打开C/C++大工程时，DevEco Studio右下角会弹出提示，建议切换索引模式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/VL9JZJdgRhCzrci3dMTg4Q/zh-cn_image_0000002821742805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=895A84E4F6DBF22BEA2B9B7E3B02DEEE826986027F67A82193EC26639A911D52)
