---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/deveco-studio-new-features-2600
fileName: deveco-studio-new-features-2600
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > DevEco Studio"
updated: "2026-09-14 03:12:04"
---
# New and Enhanced Features

This document covers the latest version of DevEco Studio. To explore feature updates in earlier versions, select the desired version from the navigation pane on the left.

#### DevEco Studio 26.0.0 Release (26.0.0.821)

#### Compatibility

The following table lists the tools provided by DevEco Studio 26.0.0.821, along with their corresponding development-state version and supported API versions.

| Item | Version | Description |
| --- | --- | --- |
| HarmonyOS SDK | HarmonyOS 26.0.0 Release SDK | - |
| HarmonyOS Emulator | 26.0.0.400 | Emulator. |
| Hvigor | 6.26.4 | Compilation and build tool for projects with API version 10 or later. |
| ohpm | 26.0.0.630 | Package management tool for OpenHarmony third-party libraries. |
| Node.js | 24.14.1 | Runtime environment for tools such as Hvigor and ohpm. |
| modelVersion | 26.0.0 | Version number in the development state. |
| [compatibleSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | Earliest compatible version: 4.0.0(10) | Earliest version compatible with the application/atomic service. |
| [compileSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 26.0.0 | SDK version for building the application/atomic service. |
| [targetSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 4.0.0(10)–26.0.0 | Target SDK version of the application/atomic service, which is between **compatibleSdkVersion** and **compileSdkVersion**. |

The following table lists the command line tools that work with DevEco Studio 26.0.0.821, along with their corresponding development-state version and supported API versions.

| Item | Version | Description |
| --- | --- | --- |
| Command Line | 26.0.0.821 | Command line tool set. |
| codelinter | 6.0.240 | Tool for checking and repairing code. |
| hstack | 6.1.0 | Tool for restoring the source code stack from the crash stack of an obfuscated release application. |
| hvigorw | 6.26.4 | Compilation and build tool for projects with API version 10 or later. |
| ohpm | 26.0.0.630 | Package management tool for OpenHarmony third-party libraries. |
| HarmonyOS Emulator | 26.0.0.400 | Emulator. |
| Node.js | 24.14.1 | Runtime environment for tools such as codelinter, hvigorw, hstack, and ohpm. |
| sdk | HarmonyOS 26.0.0 Release SDK | - |
| modelVersion | 26.0.0 | Version number in the development state. |
| [compatibleSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | Earliest compatible version: 4.0.0(10) | Earliest version compatible with the application/atomic service. |
| [compileSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 26.0.0 | SDK version for building the application/atomic service. |
| [targetSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 4.0.0(10)–26.0.0 | Target SDK version of the application/atomic service, which is between **compatibleSdkVersion** and **compileSdkVersion**. |

#### New and Enhanced Features

**Environment setup**

- Adds support for displaying, by default, the highest API version whose cumulative device share exceeds 90% as the Compatible SDK when creating a project. Adds the View API version distribution button for viewing the usage share of each API version across HarmonyOS devices. For details, see Creating a Project.

**Writing and debugging apps**

- Adds support for viewing more state variable binding relationships in ArkUI components. For details, see Editor Basics.
- Optimizes symbol import handling when files are moved across modules. The index is updated accordingly when files are moved into or out of a module. For details, see Code Refactoring.
- Adds support for external USB cameras in the Emulator. When no camera is available, the Emulator provides a virtual camera for simulating the photo capture process. For details, see Camera.
- Adds support for simulating network disconnection in the Emulator. For details, see Network Disconnection Simulation.
- Adds support for using commands to obtain UI layout information, tap and swipe the screen, and enter text in the Emulator. For details, see Using the Emulator via the CLI.
- Adds support for using the mouse wheel in the crown area of the wearable emulator to simulate crown rotation. For details, see Crown.
- Adds location simulation capabilities to DevEco Studio for debugging and testing location-related app features. For details, see Location Simulation.
- Enhances database debugging with support for executing multiple SQL statements and executing one or more selected SQL statements. For details, see Database Debugging.
- Adds support in DevEco Studio for parsing app coredump files to help you quickly locate issues. For details, see Parsing App minidump/coredump Files.
- Adds support in HWASan for parsing the pseudocode, method parameters, and variable names and values corresponding to an error stack. For details, see Using HWASan.
- Adds support for collecting incremental code coverage statistics in instrument, local, and black-box coverage tests. For details, see Running Instrument Tests from the CLI, Running Local Tests from the CLI, and Black-Box Coverage Testing.
- Adds support for providing a problem description and uploading image or video files when submitting DevEco Studio logs. For details, see Uploading Logs.

**Building apps**

- Adds the deduplicateSo field under packOptions in the project-level build-profile.json5 file. This field specifies whether to remove duplicate SO files from HAPs and HSPs when building an app to reduce the app bundle size. For details, see Project-level build-profile.json5 File.
- Adds support for merging and packaging a bytecode HAR together with all its dependencies into a standalone HAR package that has no external dependencies and can be used directly. For details, see Merging Multiple HARs for Packaging.
- Adds support for configuring dependencies by target, product, and buildMode to build artifacts for multiple targets. For details, see Configuring Multi-Target Dependencies Using a Plugin.

**Optimizing app performance**

- Adds the following capabilities to the ArkTS Snapshot lane. For details, see Basic Operations with Memory Snapshot Analysis
  - Adds support for obtaining the dominator tree of a node with one click. By displaying the dominator chain from GC Roots to the target instance in the dominator tree, you can directly identify the dominator responsible for a memory leak. Breaking the reference from the dominator in the path releases the associated memory, enabling more precise and efficient memory leak troubleshooting.
  - Adds support for exporting data on the Shortest Paths tab to a local directory.
  - Adds support for viewing unobfuscated source code paths for shortest paths in ArkTS heap snapshots and navigating to the corresponding code locations in the project, facilitating debugging.
  - Adds support for displaying constructors or objects based on different clustering rules in the Statistics area of the ArkTS Snapshot lane.
  - Adds support for locating a target object by object ID in the Statistics area of the ArkTS Snapshot lane.
  - Adds support for importing one or more .jsleaklist files independently, with the matching .rawheap files automatically imported. When one or more .rawheap files are imported, the matching .jsleaklist files are also automatically imported.
- Adds the following capabilities to the Allocation template. For details, see Memory Analysis Overview.
  - Adds the Native Leaks lane for marking memory leak locations.
  - Adds support for parsing memory objects in the ArkTS Snapshot lane.
  - Adds support for exporting allocation stack data to a local directory.
  - Adds support for displaying the call stack with the largest memory allocation that passes through a selected stack frame and the ArkTS object list in the More area. This capability is available when recording the ArkTS Snapshot lane, regardless of whether statistics mode is enabled. To use this capability, select a range in the All Heap & Anonymous VM, All Heap, or Native Heap sub-lane and click any stack frame.
  - Adds the Collect Only Unreleased Memory Events option, which controls whether call stack data for released memory is retained during recording.
- Adds the FileSystem template for locating I/O latency issues by analyzing the read and write duration of logical and physical I/O for the app and the entire device (all apps on the device), together with app logic. For details, see I/O Latency Analysis: FileSystem.
- Adds support for displaying call stacks for release apps with profileable set to true in the app.json5 file. For details, see Basic Time Analysis: Time.

**Command line tools**

- Adds support for specifying a file for stack parsing with the hstack tool. For details, see Using hstack.
- Adds the symlink_for_local_dep option to the ohpmrc configuration file. During ohpm install, symbolic links can be created for the extracted paths of local HAR dependencies. For details, see ohpmrc.
- Adds support for --no options to ohpm commands whose parameters are of the Boolean type and default to true, including --no-strict_ssl, --no-resolve_conflict, --no-install_all, and --no-experimental-concurrently-safe. For details, see Common Commands.
- Adds the arktsdoc tool, which can quickly generate reference documentation from information to be exposed externally in code files, such as variables, methods, interfaces, and classes, through the command line. For details, see ArkTSDoc Generator (arktsdoc).

#### DevEco Studio 26.0.0 Beta2 (26.0.0.621)

#### Compatibility

The following table lists the tools provided by DevEco Studio 26.0.0.621, along with their corresponding development-state version and supported API versions.

| Item | Version | Description |
| --- | --- | --- |
| HarmonyOS SDK | HarmonyOS 26.0.0 Beta2 SDK | - |
| HarmonyOS Emulator | 26.0.0.300 | Emulator. |
| Hvigor | 6.26.2 | Compilation and build tool for projects with API version 10 or later. |
| ohpm | 26.0.0.410 | Package management tool for OpenHarmony third-party libraries. |
| Node.js | 24.14.1 | Runtime environment for tools such as Hvigor and ohpm. |
| modelVersion | 26.0.0 | Version number in the development state. |
| [compatibleSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | Earliest compatible version: 4.0.0(10) | Earliest version compatible with the application/atomic service. |
| [compileSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 26.0.0 | SDK version for building the application/atomic service. |
| [targetSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 4.0.0(10)–26.0.0 | Target SDK version of the application/atomic service, which is between **compatibleSdkVersion** and **compileSdkVersion**. |

The following table lists the command line tools that work with DevEco Studio 26.0.0.621, along with their corresponding development-state version and supported API versions.

| Item | Version | Description |
| --- | --- | --- |
| Command Line | 26.0.0.621 | Command line tool set. |
| codelinter | 6.0.240 | Tool for checking and repairing code. |
| hstack | 6.0.0 | Tool for restoring the source code stack from the crash stack of an obfuscated release application. |
| hvigorw | 6.26.2 | Compilation and build tool for projects with API version 10 or later. |
| ohpm | 26.0.0.410 | Package management tool for OpenHarmony third-party libraries. |
| HarmonyOS Emulator | 26.0.0.300 | Emulator. |
| Node.js | 24.14.1 | Runtime environment for tools such as codelinter, hvigorw, hstack, and ohpm. |
| sdk | HarmonyOS 26.0.0 Beta2 SDK | - |
| modelVersion | 26.0.0 | Version number in the development state. |
| [compatibleSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | Earliest compatible version: 4.0.0(10) | Earliest version compatible with the application/atomic service. |
| [compileSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 26.0.0 | SDK version for building the application/atomic service. |
| [targetSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 4.0.0(10)–26.0.0 | Target SDK version of the application/atomic service, which is between **compatibleSdkVersion** and **compileSdkVersion**. |

#### New and Enhanced Features

**Environment setup**

- Adds support for adding Agent and AgentUI to modules in projects of API version 26.0.0 or later. Agent provides agent extension capabilities, while AgentUI enables the display of the on-device Agent UI. For details, see Adding an Ability.

**Writing and debugging apps**

- Adds compatibility rules to CodeLinter. For details, see Rule Changes.
- Adds support for debugging native child processes in DevEco Studio. For details, see Debugging Native Child Processes.
- Adds support for using wildcards in the include and exclude fields of the coverage-filter.json5 file to filter files and folders. For details, see Filtering Files for Coverage Test.
- Adds the following two fields to the coverage-filter.json5 file. For details, see Filtering Files for Coverage Test.
  - Adds the includeHar field for specifying remote-source HAR packages to be included in coverage testing.
  - Adds the extraAbilities field for specifying Ability paths to generate black-box coverage data.

**Building apps**

- Adds the hvigor.daemon.idleTimeout field under properties in the hvigor-config.json5 file for setting the maximum idle time of the daemon process. The idle time starts from the completion of the last build task. The daemon process exits when the maximum idle time is exceeded. For details, see hvigor-config.json5 File.
- Adds the disableStrictCheckPaths field under strictMode in the project-level build-profile.json5 file for specifying the directory names of third-party libraries that do not require strict checks. For details, see Project-level build-profile.json5 File.
- Adds the getOhpmDependencyInfoV2 and getOhpmRemoteHspDependencyInfoV2 APIs to Hvigor to replace the existing getOhpmDependencyInfo and getOhpmRemoteHspDependencyInfo APIs, respectively For details, see Plugin Context.

**Optimizing app performance**

- Adds GlobalHandleObject as a common object under the (handle) tag. It records the napi_ref address and establishes the reference relationship between napi_ref and an ArkTS object. For details, see Case: Analyzing ArkTS Memory Leaks.

#### DevEco Studio 26.0.0 Beta1 (26.0.0.461)

#### Compatibility

The following table lists the tools provided by DevEco Studio 26.0.0.461, along with their corresponding development-state version and supported API versions.

| Item | Version | Description |
| --- | --- | --- |
| HarmonyOS SDK | HarmonyOS 26.0.0 Beta1 SDK | - |
| HarmonyOS Emulator | 26.0.0.200 | Emulator. |
| Hvigor | 6.26.1 | Compilation and build tool for projects with API version 10 or later. |
| ohpm | 26.0.0.410 | Package management tool for OpenHarmony third-party libraries. |
| Node.js | 24.14.1 | Runtime environment for tools such as Hvigor and ohpm. |
| modelVersion | 26.0.0 | Version number in the development state. |
| [compatibleSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | Earliest compatible version: 4.0.0(10) | Earliest version compatible with the application/atomic service. |
| [compileSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 26.0.0 | SDK version for building the application/atomic service. |
| [targetSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 4.0.0(10)–26.0.0 | Target SDK version of the application/atomic service, which is between **compatibleSdkVersion** and **compileSdkVersion**. |

The following table lists the command line tools that work with DevEco Studio 26.0.0.461, along with their corresponding development-state version and supported API versions.

| Item | Version | Description |
| --- | --- | --- |
| Command Line | 26.0.0.461 | Command line tool set. |
| codelinter | 6.0.240 | Tool for checking and repairing code. |
| hstack | 6.0.0 | Tool for restoring the source code stack from the crash stack of an obfuscated release application. |
| hvigorw | 6.26.1 | Compilation and build tool for projects with API version 10 or later. |
| ohpm | 26.0.0.410 | Package management tool for OpenHarmony third-party libraries. |
| HarmonyOS Emulator | 26.0.0.200 | Emulator. |
| Node.js | 24.14.1 | Runtime environment for tools such as codelinter, hvigorw, hstack, and ohpm. |
| sdk | HarmonyOS 26.0.0 Beta1 SDK | - |
| modelVersion | 26.0.0 | Version number in the development state. |
| [compatibleSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | Earliest compatible version: 4.0.0(10) | Earliest version compatible with the application/atomic service. |
| [compileSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 26.0.0 | SDK version for building the application/atomic service. |
| [targetSdkVersion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619) | 4.0.0(10)–26.0.0 | Target SDK version of the application/atomic service, which is between **compatibleSdkVersion** and **compileSdkVersion**. |

#### New and Enhanced Features

**Writing and debugging apps**

- Adds support for developing projects of API version 26.0.0.
- Adds the load/unload modules to DevEco Studio, allowing you to load modules as needed to reduce memory usage and improve code indexing efficiency. For details, see Unloading and Loading a Module.
- Adds support for viewing relationships between state variables in the editor. For details, see View Binding Relationships of ArkUI Component State Variables.
- Adds correctness rules to CodeLinter. For details, see Rule Changes.
- Adds support for performing static checks on C/C++ code using a custom Clang-Tidy. For details, see Clang-Tidy Code Inspection.
- Adds more open capabilities to debug signing for associated registered apps and support for requesting ACL permissions in DevEco Studio. For details, see Configuring a Debug Signature.
- Adds support for simultaneously previewing the UI of an app at eight typical breakpoints in DevEco Studio. For details, see Multi-Breakpoint Preview.
- Adds support for scenario-based simulation through emulator commands. For details, see Scenario-based Simulation.
- Adds startup acceleration for native debugging. After the first debugging session is complete, the debug server remains active, significantly reducing the time required to establish a debug connection for subsequent sessions. For details, see Speeding Up Native Debugging Startup.
- Adds support for mirroring a device screen to DevEco Studio. For details, see Mirroring Device Screens.
- Enhances database debugging with SQL syntax highlighting, auto-completion for keywords and table fields, and visual editing of table data. For details, see Database Debugging.
- Adds support in DevEco Studio for parsing minidump files generated by app crashes and displaying exception stacks, helping you quickly analyze and locate issues. For details, see Parsing App Minidump Files.
- Adds support for filtering HiLog logs by log tag For details, see Filtering Logs by Log Tag.
- Adds support for locating memory overflow, app freeze, and resource leak issues. For details, see Using Operation Analyzer.

**Building apps**

- Adds the apiCompatibilityCheck field under strictMode in the project-level build-profile.json5 file for setting the ArkTS API compatibility check level. For details, see Project-level build-profile.json5 File.
- Adds the tsImportSoCheck field under tscConfig in the project-level build-profile.json5 file for specifying whether to perform type resolution on symbols imported from .so files in .ts files during compilation. For details, see Project-level build-profile.json5 File.
- Adds the enableSoDirCollection field under nativeLib in the HAP/HSP module-level build-profile.json5 file for specifying whether .so files in subdirectories of libs/{ABI}/ can be loaded in .ets files. For details, see Configuring for C++ Builds.
- Adds a switch to the Settings page of DevEco Studio for improving C++ compilation efficiency during sync. For details, see Improving C++ Compilation Efficiency in the Sync Phase with syncNative.
- Adds the getAllDependencyInfo API to Hvigor for obtaining all dependency information of a project or module. For details, see getAllDependencyInfo (project) and getAllDependencyInfo (module).

**Optimizing app performance**

- Adds the ArkWeb PA and JS Heap subtracks to the Memory track for displaying Malloc memory allocations and JS heap memory usage of the ArkWeb Render process, respectively. For details, see Memory Analysis Overview.
- Adds the Statistics tab to the Memory track for collecting statistics on the minimum, maximum, and average number of virtual memory regions, as well as the minimum, maximum, and average PSS memory. For details, see Memory Analysis Overview.

**Publishing apps**

- Adds support for release re-signing of app packages during package upload. You can complete the re-signing process in DevEco Studio without manually downloading the certificate and Profile from AppGallery Connect. For details, see Release.

**Command line tools**

- Adds emulator support on Linux. For details, see Using the Emulator.
- Adds the auto_skip_install configuration item to the ohpmrc file for automatically skipping installation when dependencies have not changed. For details, see ohpmrc.
- Adds the metadata_cache_effective and metadata_cache configuration items to the ohpmrc file for setting the metadata cache expiration time and enabling the reading of cached metadata files, respectively. For details, see ohpmrc.
