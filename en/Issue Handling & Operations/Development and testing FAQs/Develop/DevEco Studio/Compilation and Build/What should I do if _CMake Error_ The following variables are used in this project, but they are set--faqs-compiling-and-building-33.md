---
title: "What should I do if 'CMake Error: The following variables are used in this project, but they are set to NOTFOUND' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-33
fileName: faqs-compiling-and-building-33
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:34"
---
# What should I do if "CMake Error: The following variables are used in this project, but they are set to NOTFOUND" is reported during compilation?

**Symptom**

An error is reported when find_path is used in a native project, because the target file is not found in the path specified by **CMAKE_SYSROOT**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/kziYMLYYQqiO4ihsMZ8rVA/en-us_image_0000002229603961.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7ED2EC6E1FC9646EDDE400F374A7F82380084EE23219F27FD4BC9739EA68F7B)

**Solution**

The **ohos.toolchain.cmake** file of the OpenHarmony SDK restricts the search path to **CMAKE_SYSROOT**.

If you need to add a search path, use the **list** API to add a custom path in **CMakeList.txt**. For example, add **D:/demo** to the search path.

list(APPEND CMAKE_FIND_ROOT_PATH_MODE_INCLUDE "D:demo")

After the path is added, you can use **find_path** to search files in the **D:/demo** directory.
