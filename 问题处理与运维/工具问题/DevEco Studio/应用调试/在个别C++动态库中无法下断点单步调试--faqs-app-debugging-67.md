---
title: "在个别C++动态库中无法下断点单步调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-67
fileName: faqs-app-debugging-67
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-10-27 03:15:02"
---
# 在个别C++动态库中无法下断点单步调试

#### 问题现象

在个别C++ so库中断点无效，编译配置Debug、not stripped。

代码里面强制插入__builtin_trap()；或者asm volatile ("brk #0")；可以生效，但是单步运行就会失效。

#### 解决方案

该动态so库是在linux虚拟机上编译的，项目运行在windows电脑上，[毕昇](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bisheng-compiler)和HarmonyOS SDK工具链编译行为不一致，路径有差异，导致毕昇的cef映射正确，HarmonyOS工具链编译的so映射错误，需要在IDE上配置[LLDB Startup Commands路径映射](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-source-code-debugging#section177418333199)。

1. 要确认.so文件中的源代码路径，即编译so库的机器的路径：/target/path/src。
2. 在IDE上的对应路径：/host/path/src。
  ```
  settings set target.source-map /target/path/src /host/path/src
  ```
