---
title: "How do I use other third-party libraries in a native project?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-34
fileName: faqs-ndk-34
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:57"
---
# How do I use other third-party libraries in a native project?

1. Place the .so library file in the **entry/libs/arm64-v8a/** directory of the native project, and place the header files of the library in the **entry/src/main/cpp** directory. You can add a folder in the **cpp** directory to store the header files of the third-party libraries.

2. In the **CMakeLists.txt** file, add the link to the .so library.

3. Include the header file of the third-party library to the **.cpp** file.

Example:

Integrate the third-party library curl to a native project.

1. Place the curl library (**libcurl.so**) in the **entry/libs/** directory of the native project, and place the **include** directory that contains the header files generated after the porting in the **entry/src/main/cpp** directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/rhbGX_sRRYCFxphC7Ooqfw/en-us_image_0000002194158760.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=97212200FDBFB566CF7B3DC6C6D607B8BF7E47C9A748724DCCAED722CBD2AAC3)

2. In the **CMakeLists.txt** file, link the .so library.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/9M__KQoxTS2z_Wajz_RdTw/en-us_image_0000002194158764.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=78B5E8AA20AE93AB6D6AE772DD110503B2330FA66CF7FAE901B0298CEE0C820F)

3. Include the header file **curl.h** to the **.cpp** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/Fv-ptg6VRquzivxUIAbotw/en-us_image_0000002229758629.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=A51FA9D670414F3552D6163858B3F7F8BB9B6F6A31A96079664052F473DFD7A5)

**Reference**

[Building an NDK Project with Prebuilt Libraries](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-prebuilts)
