---
title: "JDK版本不匹配导致编译失败问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0012
fileName: compiling-and-building-faq-0012
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:23"
---
# JDK版本不匹配导致编译失败问题排查

**Q：通过命令行方式构建HarmonyOS应用或元服务过程中出现构建失败，现象如下图所示。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/5CF6a3TlQjOo-NlyhKS9Ng/zh-cn_image_0000002799531795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=C33BF8CE3E15B4C4462A1B233F3D0B4B668A4C7241BA5BB07685DF053B1C5C83)

**A**：该问题需使用配套的JDK 17版本解决，请根据如下方法进行修正：

1. 下载并安装JDK 17版本。
2. 修改JAVA_HOME环境变量，取值为JDK 17。如果是Linux系统，可参考命令行方式构建服务或应用的配置JDK。
