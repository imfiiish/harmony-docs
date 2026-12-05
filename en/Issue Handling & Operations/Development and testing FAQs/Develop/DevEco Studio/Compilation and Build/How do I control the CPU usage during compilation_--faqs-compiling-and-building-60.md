---
title: "How do I control the CPU usage during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-60
fileName: faqs-compiling-and-building-60
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:37"
---
# How do I control the CPU usage during compilation?

Add the following configuration to **buildOption.arguments** in the module-level **build-profile.json5** file to specify the CMake build arguments. The sample code is as follows:

```
{
  "buildOption": {
    "arguments": [
      "-DCMAKE_BUILD_PARALLEL_LEVEL=2",
      "-DCMAKE_LINK_PARALLEL_LEVEL=2"
    ]
  }
}
```

This configuration specifies that two processors are used for build and linking, respectively.

```
"buildOption": {
  "externalNativeOptions": {
    "path": "../cpp/CMakeLists.txt",
    "arguments": "-DCMAKE_JOB_POOL_COMPILE:STRING=compile -DCMAKE_JOB_POOL_LINK:STRING=link -DCMAKE_JOB_POOLS:STRING=compile=2;link=2",
    "cppFlags": "",
    "abiFilters": [
      "x86_64",
      "arm64-v8a"
    ]
  }
},
```
