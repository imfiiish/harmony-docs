---
title: "HAR包中使用window作为Toast时无法引入页面组件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-package-structure-8
fileName: faqs-package-structure-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构"
updated: "2026-10-27 03:20:19"
---
# HAR包中使用window作为Toast时无法引入页面组件

**问题现象**

在HAR包中使用一个window作为弹窗，该window通过一个page页面实现。使用window.setUIContent方法引入page时，出现导入失败的问题。

**解决措施**

1. HAR不包含page，建议在HAP中声明窗口以放置HAR或HSP组件。
2. 实现弹窗Toast，可以使用ArkTS组件来自定义弹窗组件。

**参考链接**

[自定义弹窗](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-methods-custom-dialog-box)
