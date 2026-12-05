---
title: "What should I do if 'error: unknown type name '_Bool'' is reported during the compilation of an HAP project?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-jsvm-2
fileName: faqs-jsvm-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > JSVM"
updated: "2026-05-15 01:46:47"
---
# What should I do if "error: unknown type name '_Bool'" is reported during the compilation of an HAP project?

**Symptom**

When a HAP project is built, the compilation tool reports "error: unknown type name '_Bool'", which indicates that the _Bool type cannot be found.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/o6lwls-eTA2JdJE1WuDJow/en-us_image_0000002229603937.png?HW-CC-KV=V1&HW-CC-Date=20261205T130708Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3FC1F0E2221819AE0D7F2C78D4EEA0C8D91852D244BB74335B9260A7A421F09)

**Possible Causes**

JSVM-API is based on C-API of the C99 standard. Pay attention to compatibility when using JSVM-API in C++ projects.

The default setting of Clang++ (the C++ compilation toolchain) provided by the current SDK version is **-std=gnu++14**. If **-std=c++xx** is specified, the default setting will be overwritten, and Clang specifies the compilation macros of strict ANSI, which correspond to C90 and does not include any GNU C extension. As a result, _Bool introduced by C99 cannot be found. The **-std=gnu++xx**option enables GNU C extension support and does not generate compilation errors.

**Solution**

Check whether the **-std=c++xx** series options (such as 11, 14, and 17) are added to the build options.

If yes, the following solutions can be used to solve this problem:

1. If the C++ version is C++14 or earlier, you can remove the -std=c++xx option. The default configuration of the compilation toolchain provided by DevEco Studio is -std=gnu++14.
2. If the C++ version must be specified, change -std=c++*xx* to -std=gnu++*xx*.
3. You can also add the -U__STRICT_ANSI__ option to the CMakeLists.txt file to solve this problem.
