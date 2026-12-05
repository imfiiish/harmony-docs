---
title: "Cross-language Code Editing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-cross-language-code-editing
fileName: ide-cross-language-code-editing
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code"
updated: "2026-12-03 06:51:10"
---
# Cross-language Code Editing

#### Generating a Glue Code Function Framework

Cross-language code editing allows you to use Node-API to encapsulate the APIs exposed to ArkTS or JS.

1. Make sure the **napi_init.cpp** file exists in the **entry** > **src** > **main** > **cpp** directory of the current C++ project. If the file does not exist, create one as follows: Place the caret at the name of a function or class (whose parameters must be of the bool, int, string, void, float, double, std::array, or std::vector type) in the header file (in .hpp, .hxx, .hh, or .h format), right-click, and choose **Generate** > **NAPI** from the shortcut menu to generate the glue code framework file **napi_init.cpp**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/cg0MVE7URLqBhZ_hSsEzXg/en-us_image_0000002792862914.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=24BF5470A5324C885FE2EBC472DD57C7E765504157FF9D824D0BDBDF1FBDB4E0)
2. When the **napi_init.cpp** file is in the preceding location, place the caret at the function or class to be invoked in the header file, right-click, and choose **Generate** > **NAPI** from the shortcut menu. The corresponding function or class will be registered in the **napi_property_descriptor** field of the **napi_init.cpp** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/EOpAfRRaQmWmtg73O_o_pw/en-us_image_0000002821742821.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A92E2D4AF6492622BF90DD1C6E8AE3DE734A2A7F3016B7697CFA22F5768B51E)
3. Add the corresponding implementation code to the TODO position in the **napi_init.cpp** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/p4QAqG0aSN-VbjJ2Y9mDXA/en-us_image_0000002821822827.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=990F17281CF1C31E6B62F23BEF6E00AE486681786BD45F2BAD5B1BB822F91D50)

#### Quickly Generating Function Definitions Across Languages

The **Generate native implementation** feature is supported in cross-language .d.ts files, allowing for the one-click generation of corresponding function definitions in C++ files.

To use this feature, hover the cursor over the name of an undefined function. In the popup window, click **Generate native implementation**, or click the red light bulb icon that appears on the page and select **Generate native implementation**, to create the function definition.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/OqaSz1SfQ6a56CuDI67wRg/en-us_image_0000002792862912.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=39989F948467D9E036CC22A34F64D50BC3E68CBA992ECD04C57ECBC762E07D3D)
