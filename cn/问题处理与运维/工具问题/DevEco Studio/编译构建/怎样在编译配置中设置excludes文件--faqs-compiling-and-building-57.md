---
title: "怎样在编译配置中设置excludes文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-57
fileName: faqs-compiling-and-building-57
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:08"
---
# 怎样在编译配置中设置excludes文件

在模块级build-profile.json5中如下进行配置：

```
"nativeLib": {
  "debugSymbol": {
    "strip": true,
    "exclude": [
      "**/3.so"
    ]
  }
},
```
