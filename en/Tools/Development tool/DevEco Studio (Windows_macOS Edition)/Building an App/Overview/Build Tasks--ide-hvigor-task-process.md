---
title: "Build Tasks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-task-process
fileName: ide-hvigor-task-process
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Overview"
updated: "2026-12-03 06:50:47"
---
# Build Tasks

This topic gives an overview of the build tasks.

#### Build Task Flowcharts

#### HAP Build Task Flowchart

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/wiYHCFCCQJqwEdTY8h1bcQ/en-us_image_0000002792863216.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2308F0324FC904043906BFD2887196A39BB103B06AA483FAED40B695109C4C63)

#### HSP Build Task Flowchart

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/yrz1cdtySyiVu1xuWMUVIA/en-us_image_0000002821823133.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F843929747E68009A863A5758C2422A299957BE28D748390AB9129D2CB5C92A7)

#### HAR Build Task Flowchart

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/QU7b_jQOQ3SpOoHss3yANw/en-us_image_0000002793023184.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E893FB35B095E7084DC22D85A4208A04F5206301E1CF57EB76DBA8E0BC58FEED)

#### Viewing Tasks with Commands

To view available tasks, run the following command in DevEco Studio:

```
hvigorw taskTree
```

All tasks available for the project and for modules in the project are displayed, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/Va8oF8rdQMKGjkBPodtIhw/en-us_image_0000002821823129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=75BEEE5A696DBCE8EDA9E1E612E3CF9B7EF0F5020FB1B96AD240CE43FE4C6122)

As shown in the preceding figure, **assembleHap** depends on **CollectDebugSymbol**, and **CollectDebugSymbol** depends on **PackageHap**. Therefore, the order of task execution is as follows: **PackageHap** > **CollectDebugSymbol** > **assembleHap**.

#### Task Categories

Tasks are divided into the following categories based on their responsibilities.

| Task Category | Description |
| --- | --- |
| Hook | Hook tasks. |
| ArkTS | Tasks related to ArkTS builds. |
| JS | Tasks related to JS builds. |
| Resources | Tasks related to resource building, processing, linking, and merging. |
| Package | Tasks related to packaging. |
| Sign | Tasks related to signing. |
| Verification | Tasks related to verifying project or dependency settings. |
| Generate | Tasks related to generating and converting prerequisite files. |
| Config | Tasks related to generating, merging, and processing configuration files. |
| Native | Tasks related to native builds. |
| Help | Tasks related to querying hvigor help information. |
| Other | Uncategorized tasks. |

#### Hook

- assembleHap: assembles a HAP.
- assembleHsp: assembles an HSP.
- assembleHar: assembles a HAR.
- assembleApp: assembles an App Pack.
- assembleDevHqf: assembles an HPF file for incremental deployment.
- HotReloadBuild: runs before the HotReloadArkTS task.
- PreviewBuild: runs before the PreviewArkTS task.
- buildHotReloadResource: runs before hot reloading.
- PreviewHookCompileResource: specifies whether to invoke RESTool to compile resources under the preview scenario.
- GenerateBuildProfile: generates the BuildProfile.ets file.
- BuildUnitTestHook: runs before resource compilation under unit testing scenarios.
- buildPreviewerResource: runs before resource compilation under preview scenarios.
- compileNative: runs before native resource compilation.
- UnitTestBuild: runs before the UnitTestArkTS task.
- test: executes the hook task for the local test.
- onDeviceTest: executes the hook task for the instrument test.

#### ArkTS

- CompileArkTS/BuildArkTS: invokes the loader using rollup to compile ArkTS source code.
- PreviewArkTS: invokes the loader using rollup to compile ArkTS source code under preview scenarios.
- HotReloadArkTS: invokes the loader using rollup to compile ArkTS source code under hot reload scenarios.
- OhosTestCompileArkTS/OhosTestBuildArkTS: invokes the loader using rollup to compile ArkTS source code under testing scenarios.
- HarCompileArkTS/HarBuildArkTS: invokes the loader using rollup to compile ArkTS source code during a HAR build.
- UnitTestArkTS: invokes the loader using rollup to compile ArkTS source code under unit testing scenarios.

#### JS

- CompileJS/BuildJS: invokes the loader to compile JS source code.
- OhosTestCompileJS/OhosTestBuildJS: invokes the loader to compile JS source code under testing scenarios.

#### Resources

- ProcessResource: processes and generates intermediate files for compiling resources in file mode.
- PreviewProcessResource: processes and generates intermediate files for compiling resources in file mode under the preview scenario.
- CompileResource: invokes RESTool to compile resources.
- PreviewCompileResource: invokes RESTool to compile resources under the preview scenario.
- ProcessLibs: collects the .so files in the HAP and HAR dependencies.

#### Package

- PackageHap: invokes the packaging tool to package a HAP.
- PackageHar: invokes the packaging tool to package a HAR.
- PackageHsp: invokes the packaging tool to package an HSP.
- PackageApp: invokes the packaging tool to package an application program package (APP).
- PackageHqf: invokes the packaging tool to package an HPF file.
- PackageSharedHar: invokes the packaging tool to package a shared HAR for an HSP.
- PackageSharedTgz: invokes the packaging tool to package an unsigned HAP and HAR generated by an HSP module into a .tgz package.
- PackageSignHar: invokes the packaging tool to package a signed HAR. It takes effect only in daemon mode.

#### Sign

- SignHap: invokes the signing tool to sign a HAP.
- SignHsp: invokes the signing tool to sign an HSP.
- SignApp: invokes the signing tool to sign an APP.
- SignHqf: invokes the signing tool to sign an HPF file.
- SignModuleRemoteHsp: invokes the signing tool to sign an HSP in the module-level ohpm repository.
- SignProjectRemoteHsp: invokes the signing tool to sign an HSP in the project-level ohpm repository.

#### Verification

- PreBuild: conducts a module-level precheck.
- PreBuildApp: conducts a project-level precheck.
- PreCheckSyscap: conducts a SysCap configuration precheck.

#### Generate

- GenerateLoaderJson: generates the loader.json file.
- GenerateMetadata: generates the metadata.json file.
- SyscapTransform: conducts a SysCap conversion task.
- MakePackInfo: generates the module-level pack.info file.
- MakeProjectPackInfo: generates the project-level pack.info file.
- ProcessPackageJson: processes the package.json file.
- ProcessOHPackageJson: processes the oh_package.json5 file.
- GeneratePackRes: generates the pack.res file.
- CreateBuildProfile: generates the BuildProfile.ets file for an HAP or HSP.
- CreateHarBuildProfile: generates the BuildProfile.ets file for a HAR.
- PrepareQuickfix: obtains the HPF file through verification and exports the file to the quickfix.json file.

#### Config

- ProcessProfile: processes the module.json5 file.
- PrepareSharedHarResource: generates package.json and module.json files for packaging the shared library.
- UnitTestProcessProfile: processes and builds the intermediate product module.json file under the UnitTestBuild scenario.
- MergeProfile: merges the module.json5 file.
- PreviewUpdateAssets: updates the module.json and main_pages.json files generated by a pre-configuration task in the stage model before compiling the preview code.

#### Native

- BuildNativeWithNinja: compiles native code into .so files.
- BuildNativeWithCmake: uses CMake to compile CPP source code.

#### Help

- tasks: displays all hvigor tasks.
- taskTree: displays the task tree involved in the current project.

#### Other

- ReplaceUnitTestIndexFile: replaces files for unit testing.
- ReplacePreviewerPage: replaces page parameters with those provided by the Previewer.
- OhosTestCopyMockConfigJson: copies the mock-config.json file to the test package when executing mock.
- clean: cleans the generated Build directory.
- collectCoverage: generates a coverage statistics report based on the collected data.

#### Sync

- init: initializes a project.

#### Init

This task is different from **init** under **Sync**. There is no specific task in this task, and it is responsible for preparing for invoking hvigor.
