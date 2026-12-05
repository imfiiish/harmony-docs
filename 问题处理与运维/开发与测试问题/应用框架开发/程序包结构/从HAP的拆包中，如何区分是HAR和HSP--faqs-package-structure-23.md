---
title: "从HAP的拆包中，如何区分是HAR和HSP"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-package-structure-23
fileName: faqs-package-structure-23
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构"
updated: "2026-10-27 03:20:19"
---
# 从HAP的拆包中，如何区分是HAR和HSP

HAP包拆包只能在module.json文件的dependencies字段看到引用的HSP模块名，看不到引用的HAR。HAR在编译时已打包在HAP包里，而HSP是单独成包的。.app文件安装时，HSP与HAP处于同一级别。

**参考链接**

[HAP](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hap-package)、[HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/har-package)、[HSP](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)
