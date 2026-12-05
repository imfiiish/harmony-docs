---
title: "Performance/Memory Optimization Practices: Multi-HAP/Multi-HSP Build"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-multi-hap-hsp-practice
fileName: ide-multi-hap-hsp-practice
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Improving Build Efficiency > Practices"
updated: "2026-12-03 06:51:21"
---
# Performance/Memory Optimization Practices: Multi-HAP/Multi-HSP Build

#### Overview

In a project with multiple HAP/HSP modules, when you execute a build (**Build Hap(s)**), a separate compilation task is initiated for each module. Each compilation task performs syntax checking, conversion, and other compilation steps on the module's dependencies. If different HAPs/HSPs depend on the same HAR module, repeated compilation checking increases the build time and memory usage.

This topic describes several common optimization solutions to reduce the build time and memory usage in certain scenarios by specifying the build startup mode, adjusting module types, and enabling common configurations.

#### Optimization Solution 1: Specifying the Build Start Mode

By selecting a proper build and run start mode, you can avoid compiling all HAPs/HSPs and only compile the affected modules and their dependencies.

- Build Start Optimization
  After modifying a single module, you can build it using either **Build Hap(s)** or **Make Module**. The differences between the two are as follows.
  | Start Mode | Behavior | Application Scenarios | Resource Consumption |
  | --- | --- | --- | --- |
  | Build Hap(s) | All HAPs and their dependencies are compiled and packaged. | When you need to generate all HAP/HSP installation packages for device installation. | High (compiling all HAPs) |
  | Make Module | Only the current module and its dependencies are compiled and packaged. | When only a single module is modified and you need to quickly verify the logic. | Low (compiling a single module) |
  Therefore, after modifying a single module, you are advised to build it using **Make Module**. This reduces the number of installation packages compiled per modification in multi-HAP/multi-HSP scenarios, thereby reducing the build time and memory usage.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/u9cQyxduR8eDaPZYtTVx9w/en-us_image_0000002821823703.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=46CEC96218688545D35332FABC825D08EB69051EF38EB3F5D3594F3F53D21AC0)
- Run Start Optimization
  Starting the build by pushing and running the package can the reduce build time and memory usage in certain scenarios. For example, when frequently making incremental changes to an HSP module without modifying its exported APIs, prioritize running this HSP module. This avoids recompiling and repackaging other unchanged HAP and HSP modules.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/LSKO4QoNT9qC_5FQEt5zIg/en-us_image_0000002821743701.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E9FD846DC22865732A66E5FCE9EB820EDA39EE30BFDC63D8F9A66BC86FCF038)

#### Optimization Solution 2: Converting HSPs to HARs

HAPs and HSPs, as well as different HSPs, may depend on the same HARs, resulting in redundant build and increased package size. If the modules do not require on-demand loading, converting HSPs to HARs can reduce the build time and memory usage, and shrink the package size.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/HjXlT1rNQL-X55xIzjYVYg/en-us_image_0000002821823707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=60ECAA4C69FA7A19354D5BB1DE71E431CF61EB2F12CBDDF5C5CCC89E1CF17266)

#### Conversion Principles

1. Top-down conversion
  - Run the ohpm list -r command to analyze the dependency chain of the project.
  - Perform the conversion starting from the top-level HSP in the dependency chain.
  - Reason: If you convert the bottom-level HSP into the HAR first, upper-layer HSPs may introduce duplicate HAR dependencies, resulting in longer build time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/z2dFakslTEqBx44S3LS3nQ/en-us_image_0000002793023754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1A57C7FEE5A3E1D7BD9DA9F37CE35EBB783EF9620C910EC875A84FA6023B54A)
2. Applicable scope
  - HSP modules that do not require the on-demand loading feature in the project.

#### Conversion Procedure

For details, see [Converting HSP to HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hsp-to-har).

#### FAQs

1. Resource file conflicts due to duplicate names
  **Symptom**
  In a single-HAP project structure, after multiple HSPs are converted to HARs, their resource files are merged into the entry module. If different HSP modules contain resources with the same name, the overwrite logic is applied based on the order of global dependency configuration, which may result in resource loss or errors.
  **Solution**
  Standardize resource names by adding unique identifiers to resource files in each module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/xI9ypU2BTNS_3xvfE8jPmA/en-us_image_0000002792863794.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFB6DDD79D94DEAFBAB1814FCE9F0C352891079B63573917A5C12859AFBC5367)
2. Worker thread loading path changes
  **Symptom**
  If a Worker thread is used in an HSP module, after HSP-to-HAR conversion, the Worker loading path rules may change due to the module type transition.
  **Solution**
  Adjust the Worker loading mode by referring to [File URL Rules in Stage Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-introduction#file-url-rules-in-stage-model).

#### Optimization Solution 3: Using Common Configurations for Performance/Memory Optimization

Additionally, there are some configurations that can further reduce the build time and memory usage, improving the overall development experience. Add the following fields to the **hvigor-config.json5** file. For details about the fields, see [Experimental Features](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-experimental-properties).

```
"properties": {
  "hvigor.task.schedule.optimization": true,   // Enable task scheduling optimization, which prioritizes execution of CompileArkTs and its dependent tasks to start the CompileArkTs task earlier and reduce the build time.
  "ohos.arkCompile.noEmitJs": true,    // Optimize intermediate compilation product generation. After optimization, no intermediate JavaScript code is generated during ArkTS compilation, reducing the compilation time and memory usage.
  "ohos.arkCompile.singleFileEmit": true     // Optimize compilation product writing. After optimization, when an individual file is parsed during ArkTS compilation, it is written to the disk, reducing the peak memory usage.
}
```
