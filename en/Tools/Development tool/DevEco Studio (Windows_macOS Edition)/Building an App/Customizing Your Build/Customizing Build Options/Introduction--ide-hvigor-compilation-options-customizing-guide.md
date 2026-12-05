---
title: "Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide
fileName: ide-hvigor-compilation-options-customizing-guide
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Customizing Your Build > Customizing Build Options"
updated: "2026-12-03 06:51:17"
---
# Introduction

Hvigor supports flexible customization of build modes. When you create a project, DevEco Studio automatically creates the **debug**, **release**, and **test** build modes. Although the **test** mode is not specified in the project-level **build-profile.json5** file, this build mode is automatically used when you start a test with the test framework.

#### Specifying a Build Mode

#### GUI-based Setting

To set **Build Mode** on the GUI, click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/Is91d2_QQ46aPSgwaFJ4QA/en-us_image_0000002821743503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=127F46265211F26A85727E9F0C812DAF290759329D9D0044C0B2AFD251B9A9A7) icon in the upper right corner.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/5W9gVKXjR7aOKbz5mMCy3Q/en-us_image_0000002821823511.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B499B0ED86E0B37C7F3B98EE6D815A5D7BE4EE6AB2A48DA5D5BC0451DB7704AA)

There are three built-in options: **<Default>**, **debug**, and **release**.

If you have defined additional build modes in the **build-profile.json5** file, the corresponding options are displayed in the **Build Mode** drop-down list.

- <Default>: default option. With this option, the release mode is used to build App Packs and the debug mode is used to build HAPs, HSPs, or HARs.
- debug: The debug mode is used to build App Packs, HAPs, HSPs, or HARs, with the debuggable option in buildOption defaulting to true. In this case, the resulting build includes extensive debugging information such as variable names, function names, and line numbers, enabling direct debugging. However, this debugging information increases the app size and may lead to reduced runtime performance.
- release: The release mode is used to build App Packs, HAPs, HSPs, or HARs, with the debuggable option in buildOption defaulting to false. In this case, the resulting build excludes extensive debugging information and contains only the necessary code and data for the app. This reduction in size, coupled with optimization in compiled bytecode, leads to improved runtime speed.

- The build mode set from the DevEco Studio GUI or the CLI only indicates the name of the selected build mode. Whether the final build product is a debug app depends on the debuggable field in the buildOption configuration. For details, see Module-level buildOption.
- Lite wearables use standard JavaScript runtime. Therefore, the build product in release mode contains JavaScript source code. Take appropriate measures to protect your code assets.

#### CLI-based Setting

- Use -p buildMode to specify a build mode. For example, specify the release mode for building the HAP of the entry module:
  ```
  hvigorw --mode module -p product=default -p module=entry@default -p buildMode=release assembleHap
  ```
- Use -p debuggable=true to specify the debug mode or -p debuggable=false to specify the release mode. For example, specify the release mode for building the HAP of the entry module:
  ```
  hvigorw --mode module -p product=default -p module=entry@default -p debuggable=false assembleHap
  ```

The default build mode is **release** for building APP Packs and **debug** for building HAPs, HSPs, or HARs.

#### Customizing a Build Mode

Hvigor supports custom build modes. Use the **buildOption** field to declare build options, and the **buildModeBinder** field to bind **target**, **buildOption**, and **buildMode**.

#### Defining Build Options

**Project-level build-profile.json5 file:**

| Parameter | Type | Mandatory | Description |  |
| --- | --- | --- | --- | --- |
| buildModeSet | Object array | No | Build mode set. Multiple build modes can be configured. |  |
|  | name | String | Yes | Name of the build mode. There are three built-in build modes, which do not require explicit configuration. **debug**: recommended for development and debugging**release**: recommended for packaging and release**test**: recommended for running the ohosTest test suite NOTE: 1. The value is globally unique in the project and is case insensitive. 2. This parameter can be declared and defined only in the project-level **build-profile.json5** file. 3. For the same build mode, configurations will be overwritten based on the order in which they are applied. Specifically, the latter configuration will overwrite the former. 4. All the three modes are customizable. |
| buildOption | Object | No | Configuration used by the build mode. For details, see [Project-level buildOption](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section14222051575). |  |
| products | Object array | No | Product category. Multiple products can be configured. For details, see [Configuring Multiple Targets and Products](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products). |  |
|  | buildOption | Object | No | Build configuration of the product. For details, see [Project-level buildOption](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section14222051575). NOTE: The **buildOption** settings specified for a product take precedence over those defined in **buildMode**. This means that, if the same **buildOption** is specified in both places, the configuration set for the product has a higher priority. |

**Module-level build-profile.json5 file**

| Parameter | Type | Mandatory | Description |  |  |
| --- | --- | --- | --- | --- | --- |
| buildOption | Object | No | Configuration used by the build mode. For details, see [Module-level buildOption](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section1010733210421). The **name**, **debuggable**, and **copyFrom** fields cannot be configured. |  |  |
| buildOptionSet | Object array | No | Build option set, which defines available build options. |  |  |
|  | name | String | Yes | Name of **buildOption**. The **buildOptionSet** configuration has a higher priority than the top-level standalone **buildOption** configuration in the file. NOTE: The value is unique in a module and is case insensitive.For the same name, configurations will be overwritten based on the order in which they are applied. Specifically, the latter configuration will overwrite the former.Three built-in options are **default**, **debug**, and **release**. |  |
| copyFrom | String | No | Name of a predefined build option in the same module to copy from. This enables you to replicate an existing build option in the same module and then override its settings as needed. NOTE: The build option for copying must be defined in the **build-profile.json5** file of the same module.If it is not, an error is generated, and the built-in default option is copied instead. |  |  |
| buildModeBinder | Object array | No | Mapping between the target and **buildOption** for a build mode. |  |  |
|  | buildModeName | String | Yes | Build mode for the mapping to be created. NOTE: **buildModeName** cannot be defined at the module level. The name must be selected from **buildModeSet** at the project level.For the three built-in build modes (**debug**, **release**, and **test**), Hvigor allocates default bindings:**debug** mode: The **debug** build option is preferentially allocated, and the **default** build option is allocated to the test package (ohosTest).**release** mode: The **release** build option is preferentially allocated, and the **default** build option is allocated to the test package (ohosTest).**test** mode: The **default** build option is allocated to the test package (ohosTest), and the **debug** build option is allocated to the main package. |  |
| mappings | Object array | No | Array that manages the binding of build options to targets. |  |  |
|  | targetName | String | Yes | Target to be bound. NOTE: The value must be selected within the module. |  |
| buildOptionName | String | Yes | Name of the build option to be bound. NOTE: The value must be selected within the module. |  |  |
| targets | config | buildOption | Object | No | Configuration used by the build mode, which takes precedence over **buildOptionSet**. For details, see [Module-level buildOption](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section1010733210421). Note that the **name**, **debuggable**, and **copyFrom** fields cannot be configured. |

#### Rules for Combining Build Options

1. By default, a project supports three build modes: debug, release, and test.
2. By default, a module supports three build options: default, debug, and release.
3. If buildModeBinder does not define the mapping between the target and buildOption:
  - release build mode: The target maps to the release option, but the default option is allocated to ohosTest.
  - debug: The target maps to the debug option, but the default option is allocated to ohosTest.
  - test: The target maps to the debug option, but the default option is allocated to ohosTest.
  - Custom build mode: All targets map to the default option.
4. The buildOption settings specified for a product in the project-level build-profile.json5 file take precedence over those defined in buildMode. This means that, if the same buildOption is specified in both places, the configuration set for the product has a higher priority.
5. The module-level buildOption value, as a common configuration, is inherited by each buildOption in buildOptionSet. If copyFrom is specified, inheritance occurs prior to copying. Consequently, the settings in buildOptionSet have a higher priority than the standalone buildOption configuration.
6. You can use the module-level buildModeBinder to identify the unique buildOption corresponding to a target. buildOption configured in targets has a higher priority and is combined with the corresponding buildOption following the rules of inheritance and overwrite.
7. Command line options have the highest priority. Based on the integrated configuration items, you can use command line options to overwrite a specific value.

#### Inheritance and Overwrite of Build Options

The precedence of build options, from highest to lowest, is as follows: CLI-based configuration, **targets** configuration, **buildOptionSet** configuration, **buildOption** configuration, **products** configuration, **buildModeSet** configuration.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/ChWCDXNUTYmuJPY84d7nhA/en-us_image_0000002821823507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=1677DA46BD3452E7AE0DB002B12B3A17D001BF15AEB5DE21179F4025678C1807)
