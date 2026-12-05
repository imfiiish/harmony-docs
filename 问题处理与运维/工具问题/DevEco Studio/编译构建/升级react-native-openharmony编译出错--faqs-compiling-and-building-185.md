---
title: "升级react-native-openharmony编译出错"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-185
fileName: faqs-compiling-and-building-185
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:14"
---
# 升级react-native-openharmony编译出错

**问题现象**

升级react-native-openharmony编译出错，类似如下报错：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/8yfMX1bJSsmATrXel5jEyQ/zh-cn_image_0000002624638608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3F72BF7BAE8B331C9ADB4926D9408FB677962331C143F9C2BCF2D916A3FF45A)

**问题原因**

旧版本的react-native-openharmony缓存还在,导致某些链接找不到。

**解决措施**

删除要编译的模块根目录下的.cxx和build目录,然后重新触发编译。
