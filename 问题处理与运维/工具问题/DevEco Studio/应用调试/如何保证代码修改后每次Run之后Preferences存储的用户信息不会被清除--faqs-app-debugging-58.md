---
title: "如何保证代码修改后每次Run之后Preferences存储的用户信息不会被清除"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-58
fileName: faqs-app-debugging-58
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-10-27 03:14:58"
---
# 如何保证代码修改后每次Run之后Preferences存储的用户信息不会被清除

如果需要在运行后保留存储在Preferences中的用户信息，可以在DevEco Studio中进行如下设置：点击“Run”->“Edit Configurations...”，进入“Debug Configurations”->“General”->“Installation Options”，勾选“Keep Application Data”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/8ZSgYmhXRg6MASZzTdzDGQ/zh-cn_image_0000002654798171.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=879E5602CDBC89472D618D4B1A4DFCE7A5F2D17BB06E833B5888DBBCE6382DF9)
