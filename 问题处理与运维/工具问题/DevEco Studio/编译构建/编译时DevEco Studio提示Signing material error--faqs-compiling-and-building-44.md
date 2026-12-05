---
title: "编译时DevEco Studio提示Signing material error"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-44
fileName: faqs-compiling-and-building-44
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:04"
---
# 编译时DevEco Studio提示Signing material error

**问题现象**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Qeut_u45QMOzJZOHxSOjWg/zh-cn_image_0000002654797871.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=40E90AEF5D5162DE0EA71357539E2D39C807D398F54491C8CF074105858A591C)

**解决措施**

删除C盘用户路径下 .hvigor 文件夹中的 meta 文件，然后重新签名并编译。
