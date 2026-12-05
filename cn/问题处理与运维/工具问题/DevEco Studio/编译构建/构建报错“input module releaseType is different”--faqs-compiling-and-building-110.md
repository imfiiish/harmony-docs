---
title: "构建报错“input module releaseType is different”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-110
fileName: faqs-compiling-and-building-110
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:10"
---
# 构建报错“input module releaseType is different”

**问题现象**

在打包APP时，如果提示“input module releaseType is different”，请检查输入模块的发布类型是否一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/Gdai035hSbaYENpsNLqt-g/zh-cn_image_0000002654837859.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=0136AAD51A44D30AAF0A594146F2647D10B36865C89E6444217F3E9FC7706F74)

**解决措施**

根据报错日志中的Warning信息提示的模块名称，检查模块间的apiReleaseType字段是否一致。

apiReleaseType字段由编译构建工具自动生成并保存在HAP/HSP包的module.json文件中。请确认各模块间该字段是否一致。如果存在不一致，需使用相同版本的SDK重新打包应用的各个模块，然后重新打包APP。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/KIE_WrMrRGig8aukuiFRqw/zh-cn_image_0000002624478548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9CC7A8F158E14E1B4FE3B9CFD2BD210A7BC18FEFD23CAEE8F7E831B588402CE)
