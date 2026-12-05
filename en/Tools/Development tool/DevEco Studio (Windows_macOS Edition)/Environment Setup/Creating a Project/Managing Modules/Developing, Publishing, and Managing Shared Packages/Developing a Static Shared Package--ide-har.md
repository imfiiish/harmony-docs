---
title: "Developing a Static Shared Package"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-har
fileName: ide-har
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > Developing, Publishing, and Managing Shared Packages"
updated: "2026-12-03 06:51:36"
---
# Developing a Static Shared Package

A [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package) is a static shared package that can contain code, C++ libraries, resource files, and configuration files (also called profiles). It enables modules and projects to share code of ArkUI components, resources, and more. Unlike a HAP, a HAR cannot be independently installed on a device. Instead, it can only be referenced as a dependency of a module. This section describes how to create a HAR module and compile a shared package.

The following figure shows the project structure of a HAR module.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/9NlPZuKyQKiOnkHdH-IFkA/en-us_image_0000002821743337.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=9287F60C95575FB49BB3DC86934F6498DCE7DDC64A8104D4DC8A794CC6FBFE40)

The fields specific to the HAR module are as follows. Other fields are the same as those of the entry or feature module. For details, see [Project Overview](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-project-overview).

- libs: a collection of .so files.
- src > main > cpp > types: a collection of C++ API description files. Subdirectories are divided by .so.
- src > main > cpp > types > liblibrary > Index.d.ts: description of the method names, input parameters, and output parameters of C++ APIs.
- src > main > cpp > types > liblibrary > oh-package.json5: description of the entry to the third-party .so package declaration file and the .so package name.
- src > main > cpp > CMakeLists.txt: CMake configuration file, which provides CMake build scripts.
- src > main > cpp > napi_init.cpp: C++ source code file of the HAR.
- Index.ets: entry to the HAR export declaration.

Since DevEco Studio 6.0.1 Beta1, you can specify the C++ language standard when creating a HAR module.

#### Creating a HAR Module

1. Right-click the top of the project directory and choose **New** > **Module** from the shortcut menu.
2. On the **Choose Your Ability Template** page, select **Static Library** and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/ktDl2DHJSKyRTkg2E0sBiA/en-us_image_0000002821823341.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=595A8D9AA27660A67D3C56BACD18BA0CE1496F7F8925419637BDCD560D0BFD80)
3. On the **Configure New Module** page, set the following parameters and click **Finish** to create a HAR module.
  - Module name: name of the new module.
  - Device type: supported device type.
  - Enable native: whether to create a module for invoking C++ code.
  - C++ Standard: C++ standard library. The options are Toolchain Default, C++11, and C++14. This parameter must be set only when Enable native is toggled on. This field is supported since DevEco Studio 6.0.1 Beta1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/L2f9nEbVR4icNu_d86D-2w/en-us_image_0000002792863422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=13870BBDBB40C24465F4DB15D6E4CEB8D9DACBD8B3AC720442B42D64C33A9D9F)
  After the creation is complete, the HAR module and related files are generated in the project directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/zinP9-mbRhGAbsy4eEPeXQ/en-us_image_0000002821743329.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0C4C9EA0BD99380CCF2FABBBA9C1E8B22FC24264F21C282C46319FE50CB38E9)

#### Building a HAR Module

When the development of a HAR module is complete, select the module name and choose **Build** > **Make Module *${libraryName}** on the menu bar to compile and build the module into a HAR. The HAR can be referenced by other modules of the same project or be uploaded to the ohpm repository for access by other developers. For more details, see [Building a HAR](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/aq547eKvSluFSd8lmoKdGA/en-us_image_0000002793023388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE96613D8421BF652A0910B7A0E0BA44010148CB84FB49855ED3B4A2EC651830)

A HAR is in .har format and is accessible in the **build** folder of the module directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/YExwlmBTSeKwXijrIyeM_Q/en-us_image_0000002793023390.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=93AA55F8B1A7203BEB492903E0473E2307B221F68842444793D93D577C09BFD4)

During compilation and build, pay attention to the following:

- C++ code in the HAR module is not directly packaged into the HAR. Instead, it is compiled into an .so file and stored in the libs directory of the HAR.
- The ResourceTable.txt file, which enables the editor of DevEco Studio to associate the resource files in the HAR for intelligent code completion, is automatically created if compilation and build is conducted on DevEco Studio. This means that, if a HAR is not compiled and built on DevEco Studio, its resource files cannot be used by the editor for intelligent code completion.
