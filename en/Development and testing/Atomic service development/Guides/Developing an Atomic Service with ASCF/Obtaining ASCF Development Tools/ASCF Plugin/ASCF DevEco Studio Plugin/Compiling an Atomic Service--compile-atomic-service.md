---
title: "Compiling an Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/compile-atomic-service
fileName: compile-atomic-service
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Obtaining ASCF Development Tools > ASCF Plugin > ASCF DevEco Studio Plugin"
updated: "2026-11-19 02:50:21"
---
# Compiling an Atomic Service

Click the run button in the upper-right corner to automatically compile and run the atomic service. The atomic service is recompiled during rebuild.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/5dXra3ekTRaznEucmTc-Ww/en-us_image_0000002818315011.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=2615B223F87887350A11281027A2928BA047A14A6250CFFD83F3932040A5D662)

#### ASCF Build Artifacts

During the ASCF build process, the content of the **ascf/ascf_src** directory is compiled into **entry/src/main/resources/rawfile**, while any subpackages are compiled into the **ascf_build** directory.

The project is then built using hvigor: In release mode, the project is built into a .app package (default save path: **build/outputs/default/AscfTodo-default-signed.app**); in debug mode, the project is built into a HAP or an HSP (if subpackages exist, the main package is saved in **entry/build** by default while the subpackages are saved in **ascf_build/subPkgName/build** as HAP/HSP files).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/9FfQQ_i6TjWft8q0H4Rz7g/en-us_image_0000002789195614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=91547BD0B148536A53FDA3EC0698786039721653997D5FEE3E3F535E9FFCC96C)

- ASCF build artifacts are HAP files, HSP files, or .app packages for HarmonyOS atomic services. These artifacts must comply with relevant [specifications](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-compile-build) of HarmonyOS.
- Ensure code security. The **ascf/ascf_src** directory is packaged into the **rawfile**. Since the build artifact contains JS source code, never store sensitive information in this directory.
- JS source maps are included by default in packages built in debug mode. This feature can be disabled using the **devtool** command-line option. Do not distribute debug packages to untrusted parties to prevent source code leakage.

You can add configuration options in the **ascfPlugin** method under the **plugins** field in the **hvigorfile.ts** file in the root directory of the project to control the compilation of the atomic service.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/8CEpqA6wRaKHJ8QqUNfoeg/en-us_image_0000002818195081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DE075DBF115405A5F3A29BC09225A4E2384184F42C97E6AA309CFCF594A74D9)

For details about the configuration options, please refer to [Command Options](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/run-ascf-cli#command-options).

**compilerOptions** indicates the compilation mode, which can be **babel** (default) or **swc**.

**skipAscfCompile** can be enabled to skip the compilation of the hvigor plugin to prevent the command line compilation result from being overwritten.
