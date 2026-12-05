---
title: "Debugging Third-Party Library Source Code"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-source-code-debugging
fileName: ide-source-code-debugging
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging"
updated: "2026-12-03 06:51:28"
---
# Debugging Third-Party Library Source Code

Third-party shared packages can be classified into two types: Harmony Archive (HAR) and Harmony Shared Package (HSP). The source code debugging methods for these two types of packages are different.

#### Distinguishing Between Bytecode HAR and Source Code HAR

HAR packages are categorized into bytecode HARs and source code HARs. A HAR package is a bytecode HAR if it meets both of the following conditions. Otherwise, it is a source code HAR. For more guidance on building source code HAR and bytecode HAR, see [Building HAR](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har).

1. The .abc file exists in the ets directory of the HAR package.
2. The oh-package.json5 file of the HAR package contains the byteCodeHar field and the value is true.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/aKLmTW_qR0Ge2DDsH8TMIg/en-us_image_0000002821742671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F409729F011A49D830CA78951DFD25CFEE5B12298369FFA9DAAC07670FB8314E)

#### Debugging the Bytecode HAR

#### Debugging C++ Code

If the HAP/HSP references a bytecode HAR package that contains C++ code, perform the following steps to debug the HAR package:

1. Choose Run > Edit Configurations > Debugger, select the Symbol Directories tab, and click + to add the .so file with debugging information, which is stored in {*ProjectPath*}/{*ModuleName*}/build/{*product*}/intermediates/libs/default/arm64-v8a.
  To generate the .so file with debugging information, add the **strip** field to the project- or module-level **build-profile.json5** file and set it to **false**. For details, see [Configuring for C++ Builds](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp#section2182144382320).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/H93gsLKtTcqA2zQubXHFQg/en-us_image_0000002792862764.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=04A0ABE08443BC1CDCD0570B57F5ED022A2D766649A9D3265AA7A93520539745)
2. When you debug an app, DevEco Studio loads the configured .so files preferentially. If these .so files contain debugging information, you can debug the source code. Since the source code file information embedded in the .so file refers to the file path at compile time, if it does not match the local source code file path, you need to associate the source files using either of the following methods:
  - Method 1: Add a command in the LLDB Startup Commands tab to create a mapping. Example:
    ```
    settings set -- target.source-map {old-path} {new-path}
    ```
    - old-path: file path at compile time.
    - new-path: local source code file path.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/LJh4KuoCSBeqH-PnazPQyA/en-us_image_0000002792862770.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB49336BE13680271D89C84991EF2F7AA5919CDF702CB9AAEEC6BF86E354C611)
  - Method 2: After the debugger steps into the assembly code, a message is displayed asking you to select the source code. Click Select File and select the local C++ source code.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/YQs4yVPKTIeEO-TCyeOq7Q/en-us_image_0000002821822679.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2899AD5F0A17BDEE2342F41DE237E81E63A5A356A04CD6F4823ECCF8BF84B733)

#### Debugging ArkTS Code

If a bytecode HAR package is compiled in debug mode in Project A (HAR package project), and Project B (host project) references this bytecode HAR package with local access to the source code of the HAR package. To debug this bytecode HAR, there are two methods: debugging in the host project or debugging in the HAR package project.

The bytecode HARs compiled in release mode do not support debugging.

- Method 1: Debugging in the host project
  1. Import the module corresponding to the bytecode HAR into the host project, and ensure that the module's directory hierarchy is consistent with that of the HAR package project. For example, all HAR modules are placed in the project root directory.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/xz2_3Zk3TkiY8LJZQr8EBQ/en-us_image_0000002793022738.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3523B5F0D650EF3A5BD665583557561C29E2D3AE1BE6367C206EB3BAA7630A67)
  2. After successful import, since the bytecode HAR compiled in debug mode contains sourceMap, the source code of the current project will be associated by default during debugging. At this point, you can directly set breakpoints in the HAR module.
- Method 2: Debugging in the HAR project by modifying the prefix configuration for attach debugging
  1. Create a demo host module of the entry type in the HAR package project. Skip this step if the host module already exists.
  2. Configure dependencies on the bytecode HAR package in the oh-package.json5 file of the demo host module.
    ```
    // oh-package.json5 of the demo host module
    "dependencies": {
      "@ohos/test_stage_ets_library": "file:./lib/test_stage_ets_library.har",
    }
    ```
    If dependencies on the bytecode HAR module, for example, **file:../test_stage_ets_library**, are configured in the **oh-package.json5** file of the demo host module, breakpoints may be invalid during debugging.
  3. Call the APIs of the HAR module in the host module of the HAR package project. Ensure that the sourceMap file of the host module contains relevant information about the HAR module after compilation.
  4. Build the HAR package project, open the sourceMap file of the host module, and search by the name specified in the HAR's oh-package.json5 file. Record the prefix path of the Index file as the value of localUrl, for example, demo|test_stage_ets_library|1.0.0.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/p7avs_zRTuOF5ngzLWeneQ/en-us_image_0000002821822671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=23C059B427EDAD4AC57A249CF501A17669E8802F880AE0E201AFDB7351640C15)
  5. After the host project application runs on the device, use the attach method in the HAR package project to debug the application. In the Debug window, obtain the prefix when the program is loaded and record it as the value of remoteUrl, for example, entry|@ohos/test_stage_ets_library|1.0.0.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/C0neJXVbSp2Znqn2VwgWcw/en-us_image_0000002821742677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=04687A3515AACD003318AEC48C98C885DCE46A5DFE137CE0E44700B27629EC22)
  6. Choose Run > Edit Configurations > Debugger > ArkTS Source Pairs, click +, and enter the values of remoteUrl and localUrl obtained in the previous two steps.
    - remoteUrl: prefix path for the application to load the HAR package.
    - localUrl: prefix path of the HAR in the locally generated sourceMap.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/GnJ3khlgSsGRxSEzxv65qQ/en-us_image_0000002821822667.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9B670851585B339445D624F9111CD63E5A836225BA948201552DD128302242B)
  7. Re-debug the host project application via the attach method in the HAR package project. Breakpoints can be added to the HAR module for debugging.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/6-U3c5LjS26e-cxsu5-5mg/en-us_image_0000002821742675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=97ED48975A13EE782D78D607EEE0A4A6E2379650DE8266C1B5AD00589CAEB45C)
  If both [Symbol Directories](#section177418333199) and **ArkTS Source Pairs** are configured in the HAR package project, ArkTS code and C++ breakpoints can be debugged at the same time in attach mode.

#### Debugging the Source Code HAR

#### Debugging C++ Code

If the HAP/HSP references a source code HAR package and the HAR package contains C++ code, perform debugging by referring to [Debugging the Bytecode HAR](#section177418333199).

#### Debugging ArkTS Code

If a project references a source code HAR package, debug this HAR package. The debugging methods vary depending on whether there is local source code.

- If there is no HAR source code on the local side, the source code in the project-level oh_modules directory is referenced during the app build and packaging process. In this case, debug the source code in the oh_modules directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/A6lPz528Q_GO1nYPsr8N6A/en-us_image_0000002821822675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BC64A9FB06033318AD05C75E010262E65127691807C985EDD5DE947D994966F)
- If there is HAR source code on the local side, associate and debug the local HAR source code in either of the following methods:
  - Method 1: Similar to the method described in Debugging the Bytecode HAR.
  - Method 2: After the debugger steps into the ArkTS code in the oh_modules directory, a message is displayed asking you to select the source code. Click Choose Sources and select the local ArkTS source code.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/vVFxf3xBRIyK3np-DRxqXA/en-us_image_0000002793022734.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=40742D596A6DBAE8FABEEC7580F1916AF83686EB5A0447A0C1F3E7CEB44E3C3D)

#### Debugging HSP Source Code

To debug the HSP source code, place the source code in the local project module and debug it by referring to [Method 1: Debugging in the host project](#li17359570194).
