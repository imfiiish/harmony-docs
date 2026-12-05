---
title: "编译报错“Property 'XX' does not exist on type 'typeof BuildProfile'”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-42
fileName: faqs-compiling-and-building-42
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:02"
---
# 编译报错“Property 'XX' does not exist on type 'typeof BuildProfile'”

**问题现象**

本地HSP模块对外提供的接口中使用了未在HAP中定义的自定义参数BuildProfileFields。HAP引用了HSP中的该接口，导致编译失败，提示“Property 'XX' does not exist on type 'typeof BuildProfile'”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/xBg2OoMoRou3uptlfat8dQ/zh-cn_image_0000002654797869.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBDC6E6ADA700A324F6DA3AFDA7AF2230847C3D3AB92A30748EEFA436677DF01)

**解决措施**

采用以下两种方式解决该问题：

- 在HAP中配置与HSP相同的自定义参数BuildProfileFields。
- 将与HSP相同的自定义参数BuildProfileFields配置到工程级build-profile.json5中。这种方法会使HSP中的自定义参数在全局生效。
