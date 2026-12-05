---
title: "What should I do if '(is the command line too long?)' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-32
fileName: faqs-compiling-and-building-32
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:34"
---
# What should I do if "(is the command line too long?)" is reported during compilation?

**Symptom**

During native project compilation, the following warning and error are reported:

Warning: The length of the project directory exceeds 250 characters.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/oKLIBsBgRom9CIeAwkygKw/en-us_image_0000002194158988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B6746641EC5EB730CD6DDC7BEC1609AAA23838A5301F5669A8F5C437895DB7E)

Error: "(is the command line too long?)".

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/24S3yiFWQISY8QqIzlkahQ/en-us_image_0000002194318604.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=149C76058DCF42091FED53CAC78D87758131DBF2D79CDADD2855EF59392DCC25)

**Solution**

**CMAKE_OBJECT_PATH_MAX** defaults to **250**. It is a variable used in CMake to limit the path length of the object file. It is used to avoid problems caused by the compiler or operating system due to long paths when the build system is generated. If the actual path length of the object file in the project exceeds this value, the compilation will fail and an error will be reported. Theoretically, there is no maximum limit on **CMAKE_OBJECT_PATH_MAX** in CMake. However, the operating system and toolchain have restrictions on the path length. For details, see the operating system and toolchain documentation.

You need to set the value of **CMAKE_OBJECT_PATH_MAX** in the **CMakeLists.txt** file of the project based on the actual path length of the object file. Do as follows:

- Method 1: Add a file name length to the default value of CMAKE_OBJECT_PATH_MAX.
  In the example, the length of the warning file **TextMeasureCache.cpp.obj** is 24 characters. Add **24** to the default value **250**, that is, **set(CMAKE_OBJECT_PATH_MAX 274)**.
- Method 2: Calculate the value of CMAKE_OBJECT_PATH_MAX based on the actual path length of the object file.
  Calculation formula: **CMAKE_OBJECT_PATH_MAX** = Total path length - Directory length + 32. Subtracting the length of the directory part is because CMake converts the directory path into a hash value, and only the length of the file name needs to be calculated.
  - The total path length is the sum of the object file directory length and object file length, which is 297 characters in the figure below.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/AaE5mGeYRhOLieGqOacF-w/en-us_image_0000002229604381.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E7CF3AEBA6356059513C5DA8F01BBE8686CC281F086B904B1FEE4DFC1413399)
  - Object file directory length: In the example, the length of __/__/__/__/__/third-party/rn/ReactCommon/react/renderer/textlayoutmanager is 74 characters.
  - Number of characters in the CMake hash value: The length of the hash value converted by CMake from a long path is fixed at 32.
  The calculation result is as follows: CMAKE_OBJECT_PATH_MAX = 297 – 74 + 32 = 255. Configure **set(CMAKE_OBJECT_PATH_MAX 255)**.
- Method 3: If the same error persists after CMAKE_OBJECT_PATH_MAX is set, save the project in a directory with a shorter path.
