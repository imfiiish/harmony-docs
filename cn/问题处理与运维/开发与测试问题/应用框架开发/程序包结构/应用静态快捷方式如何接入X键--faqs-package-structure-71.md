---
title: "应用静态快捷方式如何接入X键"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-package-structure-71
fileName: faqs-package-structure-71
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构"
updated: "2026-10-27 03:20:19"
---
# 应用静态快捷方式如何接入X键

**现有机制：**

X键当前已经支持将应用的静态快捷方式，添加至X键的九宫格面板，后续用户可以通过单击X键呼出九宫格面板后，点击已添加进来的静态快捷方式图标，快速启动，一键直达。注：当前X键九宫格面板对所有应用开放静态快捷方式，X键双击/长按列表中只对部分应用开放静态快捷方式。

**适用场景：**

应用的功能入口深，操作步骤复杂。

**实现方案：**

应用的静态快捷方式可以接入X键的前提是，应用需要创建自己的静态快捷方式，创建出来的静态快捷方式，在桌面长按应用图标，图标上方会显示静态快捷方式（注：桌面上最多显示4个静态快捷方式），另外X键编辑界面中也会显示（注：X键编辑界面暂不限制应用静态快捷方式的显示数量），并且可以点击快捷方式后面的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/E0Y794SjS6ueKBXnPhLfpw/zh-cn_image_0000002624475872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=363FB2CA422CE1CAA15B9A88538E39E3D95CAC067E7A24FCD5ACED66981E1941)图标添加至X键九宫格面板，具体效果如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/pJj25HNVQ7izdQpmFPYyZA/zh-cn_image_0000002654835177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4B606609E2D78D2290B42C2A79C002CEFC78411CFADDA6C6BA0B12BF567CA91)

**参考链接：**

[创建应用静态快捷方式](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/typical-scenario-configuration)
