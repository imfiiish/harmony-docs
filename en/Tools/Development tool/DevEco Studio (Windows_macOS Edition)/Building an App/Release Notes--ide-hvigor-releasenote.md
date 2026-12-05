---
title: "Release Notes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-releasenote
fileName: ide-hvigor-releasenote
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App"
updated: "2026-12-03 06:50:13"
---
# Release Notes

#### DevEco Studio 26.0.1 Release

- Added support for configuring the abiFilters field in the project-level and module-level build-profile.json5 files to armv8m or riscv32 (available only for lite wearables). For details, see Configuring for C++ Builds.
- Added the include field under filter in the project-level and module-level build-profile.json5 files to specify the native build products to be packaged. Files in hidden directories can be packaged, while hidden files cannot. For details, see Configuring for C++ Builds.

#### DevEco Studio 26.0.0 Release

- Added the deduplicateSo field to packOptions in the project-level build-profile.json5 file to specify whether to remove duplicate .so files from the HAP and HSP during app build to reduce the app package size. For details, see Project-level build-profile.json5 File.
- Added support for merging a bytecode HAR and all its dependencies into a single, self-contained HAR with no external dependencies, ready for direct use. For details, see Merging Multiple HARs for Packaging.
- Added support for customizing dependencies by target, product, and build mode to build multi-target products. For details, see Configuring Multi-Target Dependencies Using a Plugin.

#### DevEco Studio 26.0.0 Beta2

- Added the hvigor.daemon.idleTimeout field under properties in the hvigor-config.json5 file to set the maximum idle duration of the daemon process. The idle duration starts upon completion of the last build task. The daemon process exits once the duration exceeds the configured maximum. For details, see hvigor-config.json5 File.
- Added the disableStrictCheckPaths field under strictMode in the project-level build-profile.json5 file. For details, see Project-level build-profile.json5 File.
- Added the getOhpmDependencyInfoV2 and getOhpmRemoteHspDependencyInfoV2 APIs to Hvigor to replace the original getOhpmDependencyInfo and getOhpmRemoteHspDependencyInfo APIs. For details, see Plugin Context.

#### DevEco Studio 26.0.0 Beta1

- Added the ohos.rollup.transform.useUnifiedAst field under properties in the hvigor-config.json5 file to specify whether to enable abstract syntax tree (AST) unification for optimization during ArkTS compilation and conversion. For details, see hvigor-config.json5 File.
- Added the apiCompatibilityCheck field under strictMode in the project-level build-profile.json5 file to set the ArkTS API compatibility check level. For details, see Project-level build-profile.json5 File.
- Added the tsImportSoCheck field under tscConfig in the project-level build-profile.json5 file to specify whether to perform type resolution on the symbols imported from the .so file in the .ts file during compilation. For details, see Project-level build-profile.json5 File.
- Added the enableSoDirCollection field under nativeLib in the HAP/HSP module-level build-profile.json5 file to specify whether the .so file in the libs/*{ABI}*/ subdirectory can be loaded in the .ets file. For details, see Configuring for C++ Builds.
- Introduced a toggle switch on the Settings page in DevEco Studio to boost C++ compilation efficiency during the sync phase. For details, see Improving C++ Compilation Efficiency in the Sync Phase with syncNative.
- Added the getAllDependencyInfo API in Hvigor to retrieve all dependency information of a project or module. For details, see getAllDependencyInfo and getAllDependencyInfo.

#### DevEco Studio 6.1.1 Release (6.1.1.290)

Added the **widget/transitiveDeps** field in the module-level **build-profile.json5** file to specify whether to collect the direct and indirect dependencies of the bytecode HAR when compiling a widget that depends on the bytecode HAR. For details, see [Module-level build-profile.json5 File](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile).

#### DevEco Studio 6.1.1 Release

Added the **strictCheckerOnly** field under **strictMode** in the project-level **build-profile.json5** file to configure whether to perform only strict syntax checks on .ets files, reducing end-to-end compilation time and improving build performance. For details, see [Project-level build-profile.json5 File](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app).

#### DevEco Studio 6.1.0 Beta1

- Added task visualization and execution capabilities for Hvigor. For details, see Task Visualization and Execution.
- Added the enableIncrementalSoCompress field under packOptions in the project-level build-profile.json5 file to specify whether to enable incremental compression during HAP/HSP builds. With this feature enabled, previously compressed .so files are reused, accelerating the packaging process. For details, see Project-level build-profile.json5 File.
- Added the qualifiersConfig field under resOptions in the module-level build-profile.json5 file to configure the qualifier directories of a HAP or an HSP module. During the build, these directories are filtered, and only matching ones are packaged into the build product. For details, see Module-level build-profile.json5 File.

#### DevEco Studio 6.0.2 Beta1

- Added the parameterFile field in the hvigor-config.json5 file to enable parameterized configuration during compilation and build. For details, see parameterFile.
- Added the ohos.defaults.autoLazyImport field under properties in the hvigor-config.json5 file to specify whether to automatically add the keyword lazy to the import statements that comply with the lazy-import syntax specification during compilation. This field can also be configured using the command line parameter -c or --config. For details, see hvigor-config.json5 File.
- Added the appWithSignedPkg field under packOptions in the project-level build-profile.json5 file to specify whether to generate an additional app package with all in its name (besides the default app package), where all HAP and HSP files inside the app package are signed. For details, see Project-level build-profile.json5 File.
- Added the disableSendableCheckRules field under strictMode in the project-level build-profile.json5 file to specify the Sendable validation rules to be disabled. For details, see Project-level build-profile.json5 File.
- Added support for target specification during standalone HAR module build within DevEco Studio. For details, see Customizing Multi-Target Builds.

#### DevEco Studio 6.0.1 Beta1

- Added the ohos.defaults.release.cmakebuildtype field under properties in the hvigor-config.json5 file to specify the CMake build type during build in release mode. For details, see hvigor-config.json5 File.
- Added the deduplicateHar field under packOptions and the idDefinedFilePath field under resOptions in the project-level build-profile.json5 file to specify whether to remove duplicate HARs from HSPs to reduce package size when multiple HAPs/HSPs depend on the same HAR during APP/HAP/HSP build. For details, see Project-level build-profile.json5 File.
- Added the enableStrictCheckOHModule field to strictMode in the project-level build-profile.json5 file to specify whether to perform strict type validation on input arguments during invocation of methods from remote HARs or HSPs. For details, see Project-level build-profile.json5 File.
- Added the autoLazyFilter field to arkOptions in the project-level and module-level build-profile.json5 files to customize the modules to which the lazy keyword is added. For details, see the Project-level build-profile.json5 File and Module-level build-profile.json5 File.
- Introduced a toggle switch in DevEco Studio to boost incremental compilation efficiency for C++ code. For details, see Improving C++ Incremental Compilation Efficiency via IClang.

#### DevEco Studio 6.0.0 Beta3

- Introduced a configuration toggle on the Settings page in DevEco Studio to optimize incremental compilation efficiency via module-level build skip logic. For details, see Module-level Skip of Incremental Judgment.
- Added the expandImportPath object under buildOption/arkOptions in the project-level and module-level build-profile.json5 files to configure the import path expansion capability, improving the runtime performance of your app. For details, see the Project-level build-profile.json5 File and Module-level build-profile.json5 File.
- Added the preloadSystemSo field under buildOption in the project-level build-profile.json5 file to specify whether to collect system .so files referenced by app entry points. The collected files will be preloaded during cold start to optimize performance. For details, see Project-level build-profile.json5 File.
- Exposed new thread pool APIs on Hvigor to submit and execute worker tasks within managed thread pools. For details, see submitWorker.
- Exposed new SDK metadata retrieval APIs on Hvigor to fetch detailed SDK information. For details, see getSdkDetails.

#### DevEco Studio 6.0.0 Beta2

#### New Features

- Added the following fields in the project-level build-profile.json5 and module-level build-profile.json5 files:
  - Added excludeHarRes under buildOption/resOptions to specify the names of third-party HAR packages to be excluded from resource compilation during HAP/HSP builds. Resources from these packages are not packaged into build products.
  - Added includeAppScopeRes under buildOption/resOptions to specify whether to package resources in the AppScope directory into build products during HSP builds.
  - Added includes under buildOption/resOptions/copyCodeResource to specify the resource files to be packaged. Other resource files will be excluded from build products. The glob pattern syntax is supported.
- Added excludePackages in the module-level build-profile.json5 file to specify the names of the source code HARs to be excluded from dynamic variable import during HAP/HSP builds. Both direct and indirect dependencies are supported. For details, see Module-level build-profile.json5 File.
- Added the includePattern and excludePattern fields under buildOption/nativeLib/filter/select in the project-level and module-level build-profile.json5 files to specify the native products to be packaged or excluded. The glob pattern syntax is supported. For details, see Configuring for C++ Builds.
- Added the following fields under properties in the hvigor-config.json5 file:
  - Added ohos.arkCompile.writeRollupCache to specify whether to write the rollup cache to the build directory.
  - Added ohos.align.deviceTypes to specify normalized device types. During app building, a module is packaged into the app package only when the device types in the module.json5 file of the HAP/HSP are a superset of ohos.align.deviceTypes.
- Added support in dependencies and postDependencies of Hvigor for referencing tasks from other modules by prefixing target tasks with *Module name*:. For details, see Basic Build Capabilities.

#### Changed Features

Added default configuration of the **enable** field with a value of **false** under **buildOption/resOptions/copyCodeResource** in module-level **build-profile.json5** upon project or module creation to exclude resource files under the **src/main/ets** directory from packaging by default.

#### DevEco Studio 6.0.0 Beta1

#### New Features

- Added the following fields under properties in the hvigor-config.json5 file:
  - Added the ohos.rollupCache.usePathPlaceholder field to specify whether to replace the absolute path in the rollup cache under the build directory with placeholders.
  - Added the ohos.rollupCache.useSourceHash field to specify whether to replace source code in the rollup cache under the build directory with corresponding hashes to reduce the cache size.
- Added the skipOhModulesLint field under buildOption/arkOptions in the project-level and module-level build-profile.json5 files to specify whether to skip ArkTS code inspection for the oh_modules directory in the project. For details, see the Project-level build-profile.json5 File and Module-level build-profile.json5 File.
- Added support for the ultra-refined mode (ultrafine) to Build Analyzer. Compared with advanced mode, ultrafine mode records more detailed trace data during ArkTS compilation. However, enabling this mode may increase compilation and build time. For details, see Setting the Build Analysis Mode and Using hvigorw.

#### Changed Features

**ArkTS log output paths changed**

Since DevEco Studio 6.0.0 Beta1, ArkTS log output paths have been changed as follows.

| **Scenario** | **Hvigor Log Parameter** | **Output Path** | **ArkTS Log Information (Before)** | **ArkTS Log Information (After)** |
| --- | --- | --- | --- | --- |
| ArkTS error | --info | stdout | null | info |
| stderr | info, warn, error | warn, error |  |  |
| --warn | stdout | null | null |  |
| stderr | info, warn, error | warn, error |  |  |
| --error | stdout | null | null |  |
| stderr | info, warn, error | error |  |  |
| Build success | --info | stdout | info, warn | info |
| stderr | error | warn, error |  |  |

**Change impact**

Log output content varies with log levels configured via the [level](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-set-options#section85176471028) field in **hvigor-config.json5** or [CLI parameters](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline#section682961710111) as below:

- ArkTS error scenarios:
  - --info: info logs are now output to stdout instead of stderr.
  - --warn: info logs are no longer printed.
  - --error: info and warn logs are no longer printed.
- Build success scenarios:
  - warn logs of ArkTS are now output to stderr instead of stdout.

**Adaptation guide**

Adjust relevant implementation based on updated log destinations listed in the above table.

#### DevEco Studio 5.1.1 Release

- Added the optimizationStrategy field under execution in the hvigor-config.json5 file to specify build modes, and added support for the --optimization-strategy=performance/memory CLI argument. For details, see hvigor-config.json5 File and Using hvigorw.
- Made the Bisheng Compiler the default compiler for new Native C++ projects and added a prompt for existing projects to switch to the Bisheng Compiler via the Try Now button.

#### DevEco Studio 5.1.1 Beta1

- Added the following fields in the project-level build-profile.json5 and module-level build-profile.json5 files:
  - Added the generateSharedTgz field under buildOption to specify whether to generate a .tgz package during HSP builds.
  - Added the ignoreResourcePattern field under buildOption/resOptions to filter out files or folders in the resources directory or a custom resource directory. Matching files are excluded from build products.
- Added the following fields under properties in the hvigor-config.json5 file:
  - Added the ohos.byteCodeHar.integratedOptimization field to specify whether to enable bytecode HAR integration optimization.
  - Added the hvigor.incremental.optimization field to specify whether to enable incremental task determination optimization.
  - Added the hvigor.task.schedule.optimization field to specify whether to enable task scheduling optimization.
- Added support for memory consumption display during builds in Build Analyzer. For details, see Viewing the Memory Usage Curve of the Build Process.

#### DevEco Studio 5.1.0 Release

- Exposed the getBuildMode API to OhosHapContext, OhosHspContext, and OhosHarContext to obtain the build mode (BuildMode) specified for the current build. For details, see getBuildMode.
- Added the maxSemiSpaceSize field under nodeOptions in the hvigor-config.json5 file, and added the --max-semi-space-size parameter to the hvigorw CLI tool to set the maximum semi-space size for young-generation memory of the daemon process. For details, see hvigor-config.json5 File and daemon.
- Added the following fields under properties in the hvigor-config.json5 file:
  - Added ohos.har.excludeHspDependencies to specify whether to exclude dependent HSPs from the output module.json during HAR builds.
  - Added ohos.obfuscationRules.optimization to specify whether to optimize collection of obfuscation configuration files for third-party dependencies when obfuscation is enabled in release mode. This optimization reduces collection time and accelerates compilation.
- Added the consumerFiles field under obfuscation in the build-profile.json5 file of the HSP module to configure the relative path of the obfuscation rule file to be passed to the integrator. For details, see Using Obfuscation for Code Hardening.
- Added the following fields in the build-profile.json5 file of the HAR module:
  - Added the packingOptions/asset object under buildOption to customize the files or directories to be packaged into build products.
  - Added the packSourceMap field under buildOption/arkOptions to specify whether to include sourceMap files in build products during bytecode HAR builds.
- Added the maxFlowDepth field under buildOption/arkOptions/tscConfig in the project-level build-profile.json5 file to set the maximum recursion depth. For details, see Project-level build-profile.json5 File.
- Added the resCompileThreads field under buildOption/resOptions in the project-level and module-level build-profile.json5 files to specify the number of threads for resource compilation. For details, see the Project-level build-profile.json5 File and Module-level build-profile.json5 File.
- Added the buildInfo task to the hvigorw CLI tool to print configuration information in the project-level or module-level build-profile.json5 file. For details, see Common options.
- Added cross-directory execution support for partial hvigorw commands without mandatory navigation to the project root directory. For details, see Command Format.
- Introduced dedicated error codes for build processes. For details, see Build Error Codes.

#### DevEco Studio 5.0.5 Release

- Added the ohos.uiTransform.Optimization field under properties in the hvigor-config.json5 file to specify whether to optimize the bundleName field in the product generated after ArkTS compilation and conversion. bundleName is defined as a variable once optimized. For details, see hvigor-config.json5 File.
- Added the reExportCheckMode field under buildOption/arkOptions in the project-level and module-level build-profile.json5 files to specify whether to intercept errors during compilation when variables imported using lazy import are re-exported in the same file. For details, see the Project-level build-profile.json5 File and Module-level build-profile.json5 File.

#### DevEco Studio 5.0.3 Release

- Added the branchElimination field under buildOption/arkOptions in project-level and HAR module-level build-profile.json5 files to specify whether to enable code branch pruning to reduce output size. When this option is enabled, unreachable code branches are pruned during builds in release mode. For details, see the Project-level build-profile.json5 File and Module-level build-profile.json5 File.
- Added the following parameters in the project-level build-profile.json5 and module-level build-profile.json5 files:
  - Added the removePermissions array under buildOption to specify redundant permissions to remove from dependent packages during compilation. Permissions declared in the module itself are not affected. This setting applies only to HAP and HSP modules.
  - Added the copyCodeResource object under buildOption/resOptions to specify whether to package resource files (non-source files) in the src/main/ets directory into build products, with support for the glob pattern syntax to exclude matching files.
- Added the ohos.arkCompile.emptyBundleName field under properties in the hvigor-config.json5 file to specify whether the bundleName field is empty for the build product. For details, see hvigor-config.json5 File.

#### DevEco Studio 5.0.2 Release

- Added the following fields in the hvigor-config.json5 file:
  - Added the ohos.collect.debugSymbol field under properties to specify whether to archive the sourceMap, nameCache, and .so files with debugging information to the product path.
  - Added the javaOptions/Xmx field to set the maximum JVM heap size, in MB. The default size is 512 MB.
- Added the following fields in the project-level build-profile.json5 and module-level build-profile.json5 files:
  - Added the excludeSoFromInterfaceHar field under buildOption/nativeLib to specify whether to exclude .so files from the HAR package during HSP builds to minimize the .tgz package size.
  - Added the autoLazyImport field under buildOption/arkOptions to specify whether to automatically add the keyword lazy to import statements that comply with the lazy-import syntax during builds.
- Added support for report.json file imports in BuildAnalyzer, allowing you to view build logs from historical builds or other projects. For details, see Importing Logs.

#### DevEco Studio 5.0.2 Beta1

#### Changed Features

**Non-empty string validation added for the name field under signingConfigs during builds**

Since DevEco Studio 5.0.2 Beta1, empty strings are prohibited for the **name** field under **signingConfigs** in the project-level **build-profile.json5** file.

**Change impact**

If the **name** field under **signingConfigs** in the project-level **build-profile.json5** file of a historical project is set to an empty string, an error will be reported during compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/VQ5jet14Qk-7a09PKInHww/en-us_image_0000002792863806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=84BD2611F95EAD319CA2CE7F29E153AE46DAB1A04900846881D4360C5C8E8E34)

**Adaptation guide**

Set the **name** field under **signingConfigs** to a non-empty string.

#### DevEco Studio 5.0.1 Release

#### New Features

- Added the ohos.arkCompile.noEmitJs field under properties in the hvigor-config.json5 file to specify whether to generate JS intermediate products during ArkTS compilation. Not generating these products reduces peak memory usage and accelerates compilation. For details, see hvigor-config.json5 File.
- Added the following APIs to Hvigor (see Plugin Context and Basic Build Capabilities for details):
  - getOverrides: Obtains the overrides settings configured in the project-level oh-package.json5 file.
  - setOverrides: Sets the overrides field in the project-level oh-package.json5 file.
  - setProperty: Sets the value of a specified key in the properties object of the hvigor-config.json5 file.
- Added support for the --max-old-space-size CLI argument in hvigorw to configure the daemon process memory limit. For details, see Setting the Daemon Memory and daemon.

#### Changed Features

**Compile-time validation added for HSP references in service widgets**

Since DevEco Studio 5.0.1 Release, the compilation fails if a service widget directly or indirectly references an HSP module.

**Change impact**

If a historical project uses a service widget and the widget page file (specified by the **src** field in the **form_config.json** file) directly or indirectly references HSP modules, the compilation fails with error messages pointing to the relevant files.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/qUEPa8uFSg-b4M8CJ5cjQA/en-us_image_0000002821823713.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC8F701386DAC810ED76DAAB5663565EA30D305B099582672A1843551AF8B8BC)

**Adaptation guide**

Locate the widget file that directly or indirectly references HSP modules based on the error message, remove all referenced HSP dependencies, and replace such dependencies with corresponding HAR modules.

#### DevEco Studio 5.0.0 Release

- Added the ohos.nativeResolver field in the hvigor-config.json5 file to specify whether to use high-performance plugins for dependency resolution during ArkTS compilation. Using high-performance plugins reduces the peak memory usage and accelerates compilation. For details, see hvigor-config.json5 File.
- Added the getOhpmRemoteHspDependencyInfo API to Hvigor for remote HSP path retrieval. For details, see Plugin Context.
- Added support for visualized analysis and troubleshooting of build performance issues using Build Analyzer. For details, see Analyzing the Build Process.
- Added support for custom Hvigor tasks and plugins. For details, see Expanding Build Capabilities.
- Added support for Hvigor lifecycle hooks for custom logic processing as needed. For details about the hooks available to developers, see Build System Lifecycle.
- Added support for build parameter retrieval at runtime. For details, see Obtaining Customized Build Parameters.
- Added the following fields in the hvigor-config.json5 file:
  - Added the ohos.fallback.target field under properties to configure a fallback target. If the specified target cannot be found in the module, build proceeds with this configured fallback target when it exists within the module.
  - Added the hvigor.memoryThreshold field under properties to configure a memory usage threshold. When build memory consumption exceeds this threshold, newly submitted compilation tasks will be suspended and queued until all ongoing compilation tasks finish.
- Added the compression field to the project-level and module-level build-profile.json5 files to specify whether to enable texture compression for image resources. For details, see the Project-level build-profile.json5 File and Module-level build-profile.json5 File.
