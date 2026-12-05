---
title: "如何使HSP包版本号统一"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-package-structure-34
fileName: faqs-package-structure-34
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构"
updated: "2026-10-27 03:20:19"
---
# 如何使HSP包版本号统一

**问题场景**

当多个业务团队各自开发各自的模块时，确保每个团队的HSP版本号一致较为困难。即使初始版本号一致，如果某个团队后续升级了版本号，其他未修改代码的团队也需重新升级版本号并重新打包。

**解决措施**

HSP和宿主HAP一起安装时，校验严格。包名、版本号、sdk版本号、releaseType需一致。可以通过打包工具：[版本归一指令（versionNormalize）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/packing-tool#版本归一指令versionnormalize)，将多个HAP、HSP的版本统一。

示例：

```
java -jar path\app_packing_tool.jar --mode versionNormalize --input-list 1.hap,2.hsp --version-code 1000001 --version-name 1.0.1 --out-path path\out\
```
