---
title: "What should I do if 'ninja: error: mkdir(xxx): No such file or directory' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-31
fileName: faqs-compiling-and-building-31
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:34"
---
# What should I do if "ninja: error: mkdir(xxx): No such file or directory" is reported during compilation?

**Symptom**

During native project compilation, the following warning and error are reported:

Warning: The length of the project directory exceeds 250 characters.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/4ARE7MtOSJGhe3mLaLoQug/en-us_image_0000002229604401.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=53AEED4CAC57440C5A3C40CAF7EAAE9BA4CF775C2B5B22E1E09FFE5E01CE7729)

Error: "ninja: error: mkdir(xxx): No such file or directory". The sample code is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/9uzeMXOYQ3uGuTB9zfgwkw/en-us_image_0000002229758889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB3DBDF08E77C99AB9BCB8DC1042DBDAE84F0D746D803DA8B82CAD5E4277C3FA)

**Solution**

The default size of **CMAKE_OBJECT_PATH_MAX** is **250**. If the actual path length of the object file in the project exceeds 250 characters, a compilation error is reported.

You need to set the value of **CMAKE_OBJECT_PATH_MAX** in the **CMakeLists.txt** file of the project based on the actual path length of the object file. The specific methods are as follows:

- Method 1: Add a file name length to the default value of CMAKE_OBJECT_PATH_MAX.
  In the example, the length of the warning file **TextMeasureCache.cpp.obj** is 24 characters. Add **24** to the default value **250**, that is, **set(CMAKE_OBJECT_PATH_MAX 274)**.
- Method 2: Calculate the value of CMAKE_OBJECT_PATH_MAX based on the actual path length of the object file.
  Calculation formula: CMAKE_OBJECT_PATH_MAX = Total path length – Length of the directory in the object file + Number of characters in the CMake hash value (fixed at 32).
  - The total path length is the sum of the object file directory length and object file length. In the figure below, the sum of the two lengths is 297 characters.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/_nvnXKHOQiW1QUgYBsvd5w/en-us_image_0000002194318624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=48E0A148595D4A3EF3B11355E5D249B1AC4CD294BDCBEE694FA50E048C5E937F)
  - Object file directory length: In the example, the length of __/__/__/__/__/third-party/rn/ReactCommon/react/renderer/textlayoutmanager is 74 characters.
  - Number of characters in the CMake hash value: The length of the hash value converted by CMake from a long path is fixed at 32.
  The calculation result is as follows: CMAKE_OBJECT_PATH_MAX = 297 – 74 + 32 = 255. Set **CMAKE_OBJECT_PATH_MAX** to **255**.
