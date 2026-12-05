---
title: "应用Debug与Release包判断常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/package-structure-faq-0009
fileName: package-structure-faq-0009
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构 > 常见问题"
updated: "2026-10-27 03:20:24"
---
# 应用Debug与Release包判断常见问题

**Q：如何判断当前应用程序是Debug包还是Release包？**

**A**：在编译构建时，Hvigor会生成BuildProfile类，可以通过该类在运行时获取编译构建参数，BuildProfile.BUILD_MODE_NAME即为编译模式。编译模式为“debug”表示Debug包，“release”则表示Release包。

参考链接：[获取自定义编译参数-能力说明](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-guide)。
