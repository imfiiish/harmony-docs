---
title: "ExternalCpp视图中显示SDK的系统API"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-25
fileName: faqs-project-management-25
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-10-27 03:14:50"
---
# ExternalCpp视图中显示SDK的系统API

**问题现象**

ExternalCpp视图中显示SDK的系统API。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/LWUR3s7vSv-MtjKefUpvsA/zh-cn_image_0000002624478440.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=B939F0B26E4790A40BA5D43E0ED1039D3DC6C9A7DA2D603DD23FC9393055D7D6)

**可能原因**

在本地存在多个DevEco Studio（包括Command Line Tools）打开同一个工程，并且使用daemon模式构建该工程。

**解决措施**

关闭多余的DevEco Studio（包括Command Line Tools）或者使用--no-daemon模式构建工程。

**参考链接**

[守护进程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-daemon)
