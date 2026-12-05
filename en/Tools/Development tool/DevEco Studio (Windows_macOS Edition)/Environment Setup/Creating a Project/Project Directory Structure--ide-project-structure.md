---
title: "Project Directory Structure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-project-structure
fileName: ide-project-structure
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project"
updated: "2026-12-03 06:50:45"
---
# Project Directory Structure

#### ArkTS Project Directory Structure (Stage Model)

ArkTS projects in the stage model support API version 10 and later versions. The project directory is shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/0gXHgGrjS--bYp94vRET6w/en-us_image_0000002793022800.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2D1D00CFA285BD6AA1442558878E0536CA1A7A29C5A9E688D0666818491AC35)

- AppScope > app.json5: global configuration of your app.
- entry: app/atomic service module, which can be built into a Harmony Ability Package (HAP).
  - src > main > ets: a collection of ArkTS source code.
  - src > main > ets > entryability: entry to your app/atomic service.
  - src > main > ets > entrybackupability: ability to back up and restore data.
  - src > main > ets > pages: a collection of pages contained in your app/atomic service.
  - src > main > resources: a collection of resource files used by your app/atomic service modules, such as graphics, multimedia, character strings, and layout files. For details about resource files, see Resource Categories and Access.
    | Directory | Resource File Description |
    | --- | --- |
    | base > element | JSON file that contains resources such as character strings, integers, colors, and styles. Each resource is defined in JSON format, including: boolean.jsoncolor.jsonfloat.jsonintarray.jsoninteger.jsonpattern.jsonplural.jsonstrarray.jsonstring.json |
    | base > media | Multimedia files, such as graphics, videos, and audios. Supported file formats include .png, .gif, .mp3, and .mp4. |
    | rawfile | Raw resource files in any format. **rawfile** does not look for resources based on the device status. You need to specify the directory, including the file name, for reference. |
  - src > main > module.json5: module configuration file in the stage model, which describes the global configuration of your app/atomic service, device-specific configuration, and HAP configuration. For details, see module.json5 Configuration File.
  - src > mock: mock capability of the test framework. For details, see Mock.
  - src > ohosTest: instrument test classes (storage directory). For details, see Instrument Test.
  - src > test: local test classes (storage directory). For details, see Local Test.
  - build-profile.json5: current module information and build configuration options, including buildOption and targets.
  - hvigorfile.ts: module-level build script.
  - obfuscation-rules.txt: obfuscation rule file. With the obfuscation feature enabled, the code will be compiled, obfuscated, and compressed during builds in release mode to protect code assets. For details, see Using Obfuscation for Code Hardening.
  - oh-package.json5: bundle name, version, entry file (type declaration file), and dependencies.
- oh_modules: information about third-party library dependencies, including third-party library files on which the app/atomic service depends.
- build-profile.json5: app-level configuration information, including the signature and product configuration.
- code-linter.json5: code check rule configurations, including the code check scope and effective rules.
- hvigorfile.ts: app-level build script.
- oh-package.json5: global configuration, including overrides, overrideDependencyMap, and parameterFile.
- oh-package-lock.json5: locked versions of app-level dependencies and cached dependency metadata.

#### C++ Project Directory Structure (Stage Model)

C++ projects in the stage model support API version 10 and later and can be developed using a combination of ArkTS and C++. The project directory is shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/238_sCWoRnWFSjZov5Wyhg/en-us_image_0000002792862828.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0F5B46D06929B1160507459B18EED2CA96B4D0ADFC46AA1F5D6C8E72971AE80)

- entry: app module, which can be built into a HAP.
  - libs > {abi}: .so files, which are packaged into the build product package by default. {abi} indicates the CPU architecture type of the device (for example, arm64-v8a).
  - src > main > cpp > types: a collection of C++ API description files.
  - src > main > cpp > types > libentry > index.d.ts: file that describes the C++ API behavior, such as the API name, input parameters, and output parameters.
  - src > main > cpp > types > libentry > oh-package.json5: configuration of the entry to the .so third-party package declaration file and third-party package names.
  - src > main > cpp > CMakeLists.txt: CMake configuration file, which provides CMake build scripts.
  - src > main > cpp > napi_init.cpp: file that defines C++ APIs.
  - src > main > ets: a collection of ArkTS source code.
  - src > main > resources: a collection of resource files used by your app, such as graphics, multimedia, character strings, and layout files. For details about resource files, see Resource Categories and Access.
    | Directory | Resource File Description |
    | --- | --- |
    | base > element | JSON file that contains resources such as character strings, integers, colors, and styles. Each resource is defined in JSON format, including: boolean.jsoncolor.jsonfloat.jsonintarray.jsoninteger.jsonpattern.jsonplural.jsonstrarray.jsonstring.json |
    | base > media | Multimedia files, such as graphics, videos, and audios. Supported file formats include .png, .gif, .mp3, and .mp4. |
    | rawfile | Raw resource files in any format. **rawfile** does not look for resources based on the device status. You need to specify the directory, including the file name, for reference. |
  - src > main > module.json5: module configuration file, which describes the global configuration of your app/atomic service, device-specific configuration, and HAP configuration. For details, see module.json5 Configuration File.
  - build-profile.json5: current module information and build configuration options, including buildOption and targets.
  - hvigorfile.ts: module-level build script.
  - obfuscation-rules.txt: obfuscation rule file. With the obfuscation feature enabled, the code will be compiled, obfuscated, and compressed during builds in release mode to protect code assets. For details, see Using Obfuscation for Code Hardening.
  - oh-package.json5: bundle name, version, entry file (type declaration file), and dependencies.
  - oh-package-lock.json5: locked versions of module-level dependencies and cached dependency metadata.
- oh_modules: information about third-party library dependencies, including third-party library files on which the app/atomic service depends.
- build-profile.json5: app-level configuration information, including the signature and product configuration.
- code-linter.json5: code check rule configurations, including the code check scope and effective rules.
- hvigorfile.ts: app-level build script.
- oh-package.json5: global configuration, including overrides, overrideDependencyMap, and parameterFile.
- oh-package-lock.json5: locked versions of app-level dependencies and cached dependency metadata.

#### JS Project Directory Structure (FA Model)

JS projects can only be built in the FA model. The following figure shows the project directory structure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/FXBEFBLuSh-7hVUcs8zVWQ/en-us_image_0000002793022798.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=751ECF431A89BADC71832590B8E4050296E5C4B7A5A698122C1381095B5C97DB)

- entry: app/atomic service module, which can be built into a HAP.
  - src > main > js: a collection of JavaScript source code.
  - src > main > js > MainAbility: entry to your app/atomic service.
  - src > main > js > MainAbility > i18n: resources in different languages, for example, UI strings and image paths.
  - src > main > js > MainAbility > pages: pages contained in MainAbility.
  - src > main > js > MainAbility > app.js: ability lifecycle file.
  - src > main > resources: a collection of resource files used by your app/atomic service, such as graphics, multimedia, character strings, and layout files. For details about resource files, see Resource Categories and Access.
    | Directory | Resource File Description |
    | --- | --- |
    | base > element | JSON file that contains resources such as character strings, integers, colors, and styles. Each resource is defined in JSON format, including: boolean.jsoncolor.jsonfloat.jsonintarray.jsoninteger.jsonpattern.jsonplural.jsonstrarray.jsonstring.json |
    | base > media | Multimedia files, such as graphics, videos, and audios. Supported file formats include .png, .gif, .mp3, and .mp4. |
    | rawfile | Raw resource files in any format. **rawfile** does not look for resources based on the device status. You need to specify the directory, including the file name, for reference. |
  - src > main > config.json: module configuration file, which describes the global configuration of your app, device-specific configuration, and HAP configuration.
  - build-profile.json5: current module information and build configuration options, including buildOption and targets.
  - hvigorfile.ts: module-level build script.
  - oh-package.json5: configuration of the entry to the third-party package declaration file and third-party package names.
- build-profile.json5: app-level configuration information, including the signature and product configuration.
- hvigorfile.ts: app-level build script.

#### C++ Project Directory Structure (FA Model)

Since version 26.0.1, C++ projects can be built in the FA model. The project directory structure is shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/cWHYEUhxQAOhpP8qB282oQ/en-us_image_0000002821742735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=F01905E1ACFC114B7208317C571E70B313145F30FF4C028AE41C1CDF2F26DA36)

- entry: app/atomic service module, which can be built into a Harmony Ability Package (HAP).
  - src > main > cpp: C/C++ source code used to build the app's shared library (.so), where the app logic is implemented.
  - src > main > cpp > CMakeLists.txt: build script, which defines the compilation rules and link dependencies.
  - src > main > cpp > main.c: entry file of the app, which hosts the lifecycle callbacks.
  - src > main > js: a collection of JavaScript source code.
  - src > main > resources: a collection of resource files used by your app/atomic service, such as graphics, multimedia, strings, and layout files. For details about resource files, see Resource Categories and Access.
    | Directory | Resource File Description |
    | --- | --- |
    | base > element | JSON file that contains resources such as strings, integers, colors, and styles. Each resource is defined in JSON format, including: boolean.jsoncolor.jsonfloat.jsonintarray.jsoninteger.jsonpattern.jsonplural.jsonstrarray.jsonstring.json |
    | base > media | Multimedia files, such as graphics, videos, and audios. Supported file formats include .png, .gif, .mp3, and .mp4. |
    | rawfile | Raw resource files in any format. **rawfile** does not look for resources based on the device status. You need to specify the directory, including the file name, for reference. |
  - src > main > config.json: module configuration file, which describes the global configuration of your app, device-specific configuration, and HAP configuration.
  - build-profile.json5: current module information and build configuration options, including buildOption and targets.
  - hvigorfile.ts: module-level build script.
  - oh-package.json5: configuration of the entry to the third-party package declaration file and third-party package names.
- build-profile.json5: app-level configuration information, including the signature and product configuration.
- hvigorfile.ts: app-level build script.
- oh-package.json5: global configuration, including overrides, overrideDependencyMap, and parameterFile.
- oh-package-lock.json5: locked versions of app-level dependencies and cached dependency metadata.
