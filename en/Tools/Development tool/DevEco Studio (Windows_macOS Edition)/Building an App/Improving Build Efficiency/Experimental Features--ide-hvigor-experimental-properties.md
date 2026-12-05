---
title: "Experimental Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-experimental-properties
fileName: ide-hvigor-experimental-properties
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Improving Build Efficiency"
updated: "2026-12-03 06:51:03"
---
# Experimental Features

To create a more agile and smooth user experience, the new version of Hvigor introduces a series of experimental features for compilation and build performance optimization. These features will significantly improve project compilation speed and reduce peak memory usage. Since some optimization solutions are still in the experimental stage, you may experience efficiency improvements with these features, but you might also encounter issues to be addressed in specific scenarios. Therefore, these features come with switches that you can toggle based on your service requirements.

#### Incremental Task Determination Optimization

**Optimization solution**

- Before optimization: The input and output methods of a task need to be called for multiple times when an incremental task is executed.
- After optimization: When an incremental task is executed, the results of the input and output methods are cached. The cached results are directly read when the methods are called again, reducing the overhead of multiple calls.

**Optimization result**: Reduces the compilation time.

**How to enable**: Add the following field to **hvigor-config.json5**. This feature is supported since DevEco Studio 5.1.1 Beta1.

```
"properties": {
  "hvigor.incremental.optimization": true
}
```

**Possible impact**: If global variables are referenced in the incremental input/output determination of a custom task, the variables may change during task execution. If the variables change, the incremental determination of related tasks becomes invalid during the next build and the tasks are executed again.

#### Task Scheduling Optimization

**Optimization solution**

- Before optimization: Tasks in the to-be-executed queue are executed in sequence. The build duration of incremental builds is affected by the start time of the CompileArkTs task. The later the CompileArkTs task starts, the longer the build duration may be.
- After optimization: By prioritizing the execution of CompileArkTs and its dependent tasks, the CompileArkTs compilation task can be started as early as possible, thereby reducing build duration.

**Optimization result**: Reduces the compilation time.

**How to enable**: Add the following field to **hvigor-config.json5**. This feature is supported since DevEco Studio 5.1.1 Beta1.

```
"properties": {
  "hvigor.task.schedule.optimization": true
}
```

**Possible impact**: None.

#### Writing a File to a Disk

**Optimization solution**

- Before optimization: During ArkTS code compilation, after an individual file is parsed, it is cached in the memory.
- After optimization: During ArkTS code compilation, after an individual file is parsed, it is written to the disk, which can reduce the peak memory usage during compilation.

**Optimization result**: Reduces the memory usage.

**How to enable**: Add the following field to **hvigor-config.json5**.

```
"properties": {
  "ohos.arkCompile.singleFileEmit": true
}
```

**Possible impact**: The timing of writing a parsed file to the disk is advanced, which may cause custom source code instrumentation plugins to execute after the file is written to the disk and thus fail to take effect.

- This field takes effect only in debug mode.
- This field has no effect during code coverage compilation.

#### AST Unification for Optimization During ArkTS Compilation

**Optimization solution**

- Before optimization: During ArkTS code compilation, each compilation stage maintains its own AST independently.
- After optimization: During ArkTS code compilation, multiple ASTs are merged into a unified AST.

**Optimization result**: Reduces the peak memory usage during compilation and shortens the full compilation time.

**How to enable**: Add the following field to **hvigor-config.json5**. This field is supported since version 26.0.0.

```
"properties": {
  "ohos.rollup.transform.useUnifiedAst": true
}
```

**Possible impact**: None.

#### Optimization of Intermediate Compilation Product Generation

**Optimization solution**

- Before optimization: During ArkTS code compilation, the ArkTS/TS code is compiled into intermediate JS code.
- After optimization: During ArkTS code compilation, no intermediate JS code is generated.

**Optimization result**: Reduces the compilation time and memory usage.

**How to enable**: Add the following field to **hvigor-config.json5**.

```
"properties": {
  "ohos.arkCompile.noEmitJs": true
}
```

**Possible impact**: None.

This field is not supported in the following scenarios, and intermediate JS code will be generated regardless of the configuration:

- FA model
- Code coverage testing
- HAR with intermediate JS code built in release mode with obfuscation enabled
- Projects for lite wearables

#### Module-level Skip of Incremental Judgment

**Use case**

Since DevEco Studio 6.0.0 Beta3, if there is a need to frequently modify code for incremental builds, you can enable this feature to speed up incremental compilation.

**Constraints**

- Before enabling this feature, a full build is required to ensure that the build product directory (build) exists.
- After enabling this feature, only modifications to content under the src directory of the module are supported; modifying content outside the src directory may cause modifications to not take effect or result in compilation issues.
- Preview and Local Test are not supported.

**Optimization solution**

- Before optimization: All tasks of each module require incremental judgment.
- After optimization: With this feature enabled, during building with modifications to content under the module's src directory, unmodified modules will not undergo incremental judgment.

**Optimization result**: Reduces the compilation time of incremental builds.

**How to enable**: Choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Build, Execution, Deployment** > **Build Tools** > **Hvigor** and select **Enable module level incremental skip for incremental build**.

**Possible impact**: If the constraints are not met, the feature setting may become invalid or compilation errors may occur.

#### Executing ohpm install Using Hvigor

Since DevEco Studio 6.0.0 Beta3, a new toggle labeled **Enable ohpm execution via hvigor** has been added to Hvigor. This option is applicable to the following two use cases.

**How to enable**

- DevEco Studio: Choose File > Settings (DevEco Studio > Preferences/Settings on macOS) > Build, Execution, Deployment > Build Tools > Hvigor and select Enable ohpm execution by hvigor.
- CLI: Add the -p enforce-ohpm=true parameter to the build command.

**Use case 1**

With this feature enabled, you can use the [excludeNodeByName()](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section14183309272) method to exclude a module that does not exist.

1. Follow the preceding steps to enable the Enable ohpm execution by hvigor toggle.
2. Add a module that does not exist in the project, for example, testModule, to the module field in the project-level build-profile.json5 file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/QdcWMqhITQqoBtxun1MSLg/en-us_image_0000002792862904.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A9F5D3664AB136D1B668FEC9C86AD829D1651942239FBE36ED23228B1DBC8DE)
3. Call the excludeNodeByName method to exclude the inexistent module testModule.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/dnO9h0NHRzKMEsDPv0tNww/en-us_image_0000002821742811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=92985A56FC65090B2CE23A0FF0C6D91C7D277A6C8FFF67B2FF119990DFF788CA)
4. Execute the build and verify its successful completion.

**Use case 2**

After methods such as [setDependenciesOpt()](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-context#section18789410129) and [setOverrides()](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-context#section469812496459) are called to dynamically modify the dependency configuration in the **oh-package.json5** file, DevEco Studio executes **ohpm install** twice when operations such as **sync** or **build** are performed. If this feature is enabled, Hvigor executes **ohpm install** only once, improving build efficiency.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/-gWUEROBQ-iFakDGBhS3Cw/en-us_image_0000002821822815.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C81E1E3734425B0F1C2D5D56FD84F030AFA0D78491534C79E184FF17D2473F16)

#### Improving C++ Incremental Compilation Efficiency via IClang

**Use case**

For DevEco Studio 6.0.1 Beta1 and later versions, if you need to frequently modify a specific C++ source file, you can enable the IClang feature to improve C++ incremental compilation efficiency. IClang is a function-level incremental compilation optimization technology for C++. For details, see [BiSheng Compiler](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bisheng-compiler#compilation-optimization-features).

**Constraints**

- IClang is supported only in debug build mode.
- The BiSheng Compiler is required for compilation, that is, nativeCompiler in the project-level build-profile.json5 file must be set to BiSheng.
- During the first modification of a C++ file, IClang identifies it as a frequently modified target and generates a cache. The efficiency gains kick in from the second incremental build onward.
- Any changes to header files, including content modifications, adjustments to import statements (order, blank lines, or formatting), will invalidate the cache and disable compilation efficiency improvements.

**How to enable**

- Method 1: Choose File > Settings (DevEco Studio > Preferences/Settings on macOS) > Build, Execution, Deployment > Build Tools > Hvigor, and select Enable C++ function level incremental compilation.
- Method 2: Add the -iclang parameter to cppFlags and cFlags in the module-level build-profile.json5 file.
  ```
  "buildOption": {
    "externalNativeOptions": {
      "cppFlags": "-iclang",
      "cFlags": "-iclang",
    }
  }
  ```

**Possible impact**: The **build-profile.json5** file is part of version control. Adding the **-iclang** parameter will automatically enable this experimental feature for all other project developers. Please ensure thorough validation of functionality before committing the configuration changes to the code repository.

#### Improving Incremental SO Compression Efficiency with enableIncrementalSoCompress

**Use case**

Since DevEco Studio 6.1.0 Beta1, if your project contains a large number of .so files and native library compression is enabled (via **compressNativeLibs** in **module.json5** or **ohos.pack.compressLevel** in **hvigor-config.json5**), you can turn on **enableIncrementalSoCompress** to boost incremental build efficiency. When this switch is enabled, unchanged .so files will reuse compressed artifacts generated in the previous build during HAP/HSP packaging to accelerate the packaging process.

**How to enable**

In the project-level **build-profile.json5** file, set the **enableIncrementalSoCompress** parameter under **buildOption** to **true**.

```
"buildOption": {
  "packOptions": {
    "enableIncrementalSoCompress": true
  }
}
```

#### Improving C++ Compilation Efficiency in the Sync Phase with syncNative

**Use case**

Since version 26.0.0, if your project includes numerous native modules and frequent sync operations are required, enable this option to speed up compilation during the sync phase.

**Optimization solution**

- Before optimization: The compileNative task runs sequentially for each module in the sync phase. Multiple separate compileNative tabs appear in the build window, each showing logs for a single module.
- After optimization: The syncNative task runs with multi-module parallel compilation. Only one unified syncNative tab exists in the build window, containing compilation logs of all modules.

**Optimization result**: The C++ compilation efficiency in the sync phase is improved.

**How to enable**

- DevEco Studio: Choose File > Settings (DevEco Studio > Preferences/Settings on macOS) > Build, Execution, Deployment > Build Tools > Hvigor and select Enable C++ syncNative compilation.
- CLI: Add the --syncNative parameter to the build command.

**Possible impact**: If there are custom plugins or tasks in the **compileNative** task phase of the **hvigorfile.ts** script, enabling this function will cause the custom plugins or tasks not to be executed since the **compileNative** task will not be triggered.
