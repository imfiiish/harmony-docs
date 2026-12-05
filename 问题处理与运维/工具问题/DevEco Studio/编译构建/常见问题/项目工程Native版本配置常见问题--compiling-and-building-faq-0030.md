---
title: "项目工程Native版本配置常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0030
fileName: compiling-and-building-faq-0030
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:26"
---
# 项目工程Native版本配置常见问题

**Q：项目工程中怎样配置Native的版本？**

**A**：在工程级build-profile.json5的app.products中如下进行配置：

```
"products": [
  {
    "name": "default",
    "signingConfig": "default",
    "compatibleSdkVersion": "26.0.0",
    "targetSdkVersion": "26.0.0",
    "runtimeOS": "HarmonyOS",
  }
],
```
