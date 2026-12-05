---
title: "应用编译打包CPU架构配置常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0004
fileName: compiling-and-building-faq-0004
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:20"
---
# 应用编译打包CPU架构配置常见问题

**Q：在编译打包时，若需移除v7a，应如何配置？**

**A**：可参考[bm工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool)。

```
"externalNativeOptions": {
  "path": "./src/main/cpp/CMakeLists.txt",
  // CMake configuration file, providing CMake build scripts
  "arguments": "",
  // Optional compilation parameters passed to CMake
  "abiFilters": [
    "x86_64",
    "arm64-v8a"
  ],
  // Used to set up the local ABI compilation environment
  "cppFlags": ""
  // Set optional parameters for the C++ compiler
},
```
