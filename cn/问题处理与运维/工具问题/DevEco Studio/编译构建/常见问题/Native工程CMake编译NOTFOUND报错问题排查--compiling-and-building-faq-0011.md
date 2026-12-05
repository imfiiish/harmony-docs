---
title: "Native工程CMake编译NOTFOUND报错问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0011
fileName: compiling-and-building-faq-0011
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:23"
---
# Native工程CMake编译NOTFOUND报错问题排查

**Q：Native工程使用find_path时出现报错，因find_path未在CMAKE_SYSROOT限定路径中找到目标文件而触发该报错，如何解决？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/LI5OYqENT-G3hyvVdB0RhA/zh-cn_image_0000002799410683.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=97CD582505F006524FBC69A857C807B9D593B3DFD56E3DD2E50D8EE20881A3C4)

**A**：OpenHarmony SDK的ohos.toolchain.cmake文件限制搜索路径为CMAKE_SYSROOT。

如果开发者需要添加搜索路径，可在CMakeList.txt中使用list接口添加自定义路径，如将"D:/demo"添加至搜索路径：

list(APPEND CMAKE_FIND_ROOT_PATH_MODE_INCLUDE "D:demo")

添加后，即可使用find_path查找"D:/demo"目录下的文件。
