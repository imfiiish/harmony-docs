---
title: "How do I correctly set the header file path in the CMakeLists.txt file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-43
fileName: faqs-ndk-43
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:59"
---
# How do I correctly set the header file path in the CMakeLists.txt file?

Refer to the following examples:

Example 1:

Directory structure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/gSOsn6x9R7iaDuAvZBvaVw/en-us_image_0000002199836868.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3995CA621A98B29104DA82D0F108187D7AAF325D3890AC7D43B4F693EE324EE)

Set the header file path in the **CMakeLists.txt** file.

include_directories(${NATIVERENDER_ROOT_PATH}/include)

Include the header file in the **napi_init.cpp** file.

#include 'test.h'

Example 2:

Directory structure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/ur9Innu6SueWiAe6QRn2lQ/en-us_image_0000002234797125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=41EF2AAD42E0FC2A3FEB34994152E9AD5A016E1C8B4F937B6E0C67D2CE748F56)

Set the header file path in the **CMakeLists.txt** file.

include_directories(${NATIVERENDER_ROOT_PATH})

Include the header file in the **napi_init.cpp** file.

#include 'include/test/test.h'

Example 3:

Directory structure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/rYjR9lFvQt-aVt1SiAOz5Q/en-us_image_0000002234956969.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=6218362304ACAAB7CF63A60D0A18EF845F04B4212D9A091579BF0870A43BBFE1)

Set the header file path in the **CMakeLists.txt** file.

include_directories(${NATIVERENDER_ROOT_PATH}/include)

Include the header file in the **napi_init.cpp** file.

#include 'test/test.h'

Example 4:

Directory structure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/K8RvU-RcRfygcsh3rY3vPw/en-us_image_0000002199996680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2DE1815D7099CD0DFF3E80840626CE5DACA9677EC23C669C6817D184B7E76EE)

Set the header file path in the **CMakeLists.txt** file.

include_directories(${NATIVERENDER_ROOT_PATH}/include/test)

Include the header file in the **napi_init.cpp** file.

#include 'test.h'
