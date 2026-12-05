---
title: "How do I set the CPU architecture for compilation and packing?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-86
fileName: faqs-compiling-and-building-86
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# How do I set the CPU architecture for compilation and packing?

**Symptom**

If you need to remove v7a during compilation and packaging, refer to the following configuration document.

**Solution**

You can refer to [Bundle Manager](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bm-tool).

```
"externalNativeOptions": {
  "path": "./src/main/cpp/CMakeLists.txt",
  //CMake configuration file, providing CMake build scripts
  "arguments": "",
  //Optional compilation parameters passed to CMake
  "abiFilters": [
    "x86_64",
    "arm64-v8a"
  ],
  //Used to set up the local ABI compilation environment
  "cppFlags": ""
  //Set optional parameters for the C++ compiler
},
```
