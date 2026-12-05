---
title: "DevEco Studio编译报“Operation not permitted”无权限错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-78
fileName: faqs-compiling-and-building-78
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:09"
---
# DevEco Studio编译报“Operation not permitted”无权限错误

**问题描述**

DevEco Studio安装完成后一直报Operation not permitted无权限，具体报错如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Ah_lnK6jSiGt0JQKarja8Q/zh-cn_image_0000002654797899.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF0643C1C88777EB7FC4E22752B1BDDA004CE6BC4DC0896710B2CF149EA3F769)

**解决方案**

通过以下命令查看是否有com.example.myapplication标识

xattr -l /path/to/es2abc

用以下命令删除该标识

xattr -d com.example.myapplication/path/to/es2abc

根因：mac系统对文件访问有限制
