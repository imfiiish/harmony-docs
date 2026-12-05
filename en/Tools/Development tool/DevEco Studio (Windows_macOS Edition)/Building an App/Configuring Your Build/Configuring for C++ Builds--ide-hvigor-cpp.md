---
title: "Configuring for C++ Builds"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp
fileName: ide-hvigor-cpp
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Configuring Your Build"
updated: "2026-12-03 06:51:09"
---
# Configuring for C++ Builds

Hvigor integrates CMake and Ninja as the build tools for C++ code. The initial configuration should suffice in most cases. Yet, you can add your custom configuration whenever necessary.

The CPP configuration includes **externalNativeOptions** and **nativeLib**. Unless otherwise specified, the configuration is supported in the project-level and module-level **build-profile.json5** files. The project-level configuration is merged with the module-level configuration (with a higher priority). For details about the merge rules and priorities, see [Rules for Merging Build Options](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section1727865610255).

#### externalNativeOptions

Native build configuration information.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| path | String | Optional | Path of the CMake build script (**CMakeLists.txt** file). |
| abiFilters | String array | Optional | Supported ABI build environment. Available options are as follows: **arm64-v8a****x86_64****armv8m** (supported since version 26.0.1)**riscv32** (supported since version 26.0.1) Only lite wearables support **armv8m** and **riscv32**. In this case, you must set **runtimeOS** to **HarmonyOS** and **nativeCompiler** to **BiSheng** in the project-level **build-profile.json5** file of the FA model project. If this parameter is not set, the default value **arm64-v8a** is used during compilation. |
| arguments | String/String array | Optional | CMake build parameters. Hvigor will pass these custom arguments to the CMake build tool. For details about the build arguments, see the official CMake documentation. These arguments will override the default ones with the same names. |
| cppFlags | String | Optional | C++ compiler parameters. Since DevEco Studio 6.0.1 Beta1, the new **-iclang** parameter has been added to improve compilation efficiency. For details, see [Improving C++ Incremental Compilation Efficiency via IClang](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-experimental-properties#section324586847). |
| cFlags | String | Optional | C compilation parameters. This field is only applicable to the module-level **build-profile.json5** file. Since DevEco Studio 6.0.1 Beta1, the new **-iclang** parameter has been added to improve compilation efficiency. For details, see [Improving C++ Incremental Compilation Efficiency via IClang](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-experimental-properties#section324586847). |
| targets | String array | Optional | Libraries and executable targets in the CMake project to build by Hvigor. This field is only applicable to the module-level **build-profile.json5** file. |

#### nativeLib

Native library (.so) configuration information.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [filter](#section17675528161517) | Object | Optional | Filter option for the native library (.so file). The priority of this item is higher than that of [napiLibFilterOption](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section1488712919295). |
| [debugSymbol](#section2182144382320) | Object | Optional | Symbol table and debugging information to be removed from the .so file. |
| headerPath | String/String array | Optional | Path of the header file to be exported. CAUTION: Do not store source code files in this path. Otherwise, the files may be packed into the product. Exercise caution when configuring this parameter. |
| collectAllLibs | Boolean | Optional | Whether to collect files with any extensions when packing the **libs** directory. **true**: All files (including files without file name extensions) are collected.**false** (default): Only .so files are collected. |
| excludeFromHar | Boolean | Optional | Whether to exclude the .so files within the dependency HAR module during HAR build. When excluded, these .so files will not be packaged into the build product. **true** (default): excluded**false**: not excluded NOTE: The setting is effective only for HAR modules. |
| excludeSoFromInterfaceHar | Boolean | Optional | Whether to exclude the .so files from the HAR package during [HSP module compilation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hsp#section1833373964217) to minimize the .tgz package size. **true**: excluded. Consequently, the HSP package contains so files, but the HAR package does not.**false** (default): not excluded. In this case, both HSP and HAR packages contain .so files. NOTE: The setting is effective only for HSP modules.The setting has no effect when the **headerPath** field is configured in the project-level or module-level **build-profile.json5** file of the HSP module. |
| excludeSoFromBinXO | String array | Optional | .so files without source code that do not require binary instrumentation when BinXO detection is enabled. Regular expression matching is supported. For details, see [HWASan: Detecting Memory Errors](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hwasan). This field is supported since DevEco Studio 6.1.0 Beta1. |
| [librariesInfo](#section969845819510) | Object array | Optional | Dependency propagation information of the .so file. This field is only applicable to the module-level **build-profile.json5** file. |
| enableSoDirCollection | Boolean | Optional | Whether to load .so files from subdirectories under **libs/*{ABI}*/** in the .ets file. **{ABI}** indicates the CPU architecture type of the device (for example, arm64-v8a). **true**: The .so files in both the **libs/*{ABI}** root directory and its subdirectories are loaded.**false** (default): Only the .so files in the **libs/*{ABI}** root directory are loaded. This field is supported since version 26.0.0. NOTE: This field can be configured only for HAPs and HSPs.If this parameter is set to **true**, duplicate .so names across the **libs/*{ABI}** root directory and its subdirectories are prohibited. |

#### filter

Filter option for the native library file. The priority of this item is higher than that of [napiLibFilterOption](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section1488712919295).

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| include | String array | Optional | Native products to be packaged. Files in hidden directories (whose names start with a dot) can be packaged, but hidden files (whose names start with a dot) cannot be packaged. The glob patterns are supported. The priority of **excludes** is higher than that of **include**. For details, see [Configuration Example](#section813742919594). This field is supported since version 26.0.1. |
| excludes | String array | Optional | Native products to exclude. The matched native products will not be packaged. The glob patterns are supported. The priority of **excludes** is higher than that of **include**. For details, see [Configuration Example](#section813742919594). |
| pickFirsts | String array | Optional | .so file with the highest priority (see [Priority of .so library files](#li143214241919)). It will be packed first. |
| pickLasts | String array | Optional | .so file with the lowest priority (see [Priority of .so library files](#li143214241919)). It will be packed last. |
| enableOverride | Boolean | Optional | Whether to allow the .so file with a higher priority to overwrite the .so file with a lower priority when these files have the same name. **true**: allowed**false** (default): not allowed |
| [select](#li1737916541996) | Object array | Optional | Options for precise selection of native products based on package name, version, and product name, enabling the inclusion or exclusion of native products in HAPs, HSPs, and HARs. The priority of **select** is higher than **excludes**, **pickFirsts**, and other configuration items. |

- Priority of .so library files
  The priority of .so library files can be configured through the **pickFirsts** and **pickLasts** options. **pickFirsts** assigns higher priority to the specified library files, while **pickLasts** assigns lower priority.
  The priority is determined by the collection order of the module's dependencies (modules or third-party packages), which are declared in the **dependencies** field in the **oh-package.json5** file. The rules are as follows:
  - Third-party packages (including remote packages and local HAR packages) always have higher priority than local dependency modules.
  - Dependencies are collected in a breadth-first traversal manner. As shown in the figure below, the priority order is: current > library0 > library1 > library5 > library2 > library3 > library4.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/g7dNEsEbQIKiQkKMavANUw/en-us_image_0000002793022762.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BB7D09CAA2FC9AD52CA037754A0E49A1280EAA5E64EA56F1CA5965DDE4CF4F0)
- select
  | Name | Type | Mandatory/Optional | Description |
  | --- | --- | --- | --- |
  | package | String | Optional | Package name. |
  | version | String | Optional | Package version. |
  | includePattern | String array | Optional | Native products to be packaged when multiple dependent packages contain native products with the same name. Glob patterns are supported. This field is supported since DevEco Studio 6.0.0 Beta2. |
  | excludePattern | String array | Optional | Native products to exclude. Glob patterns are supported. By default, all native products are packaged. The priority of **excludePattern** is higher than that of **includePattern**. This field is supported since DevEco Studio 6.0.0 Beta2. |
  | include | String array | Optional | Native products to be packaged when multiple dependent packages contain native products with the same name. This field is marked as deprecated since DevEco Studio 6.0.0 Beta2. You are advised to use the **includePattern** field instead. |
  | exclude | String array | Optional | Native products to exclude. By default, all native products are packaged. This field is marked as deprecated since DevEco Studio 6.0.0 Beta2. You are advised to use the **excludePattern** field instead. |
  **includePattern**/**excludePattern** and **include**/**exclude** cannot be configured at the same time.
  **Example 1**: The entry module depends on the HAR packages **har** (**@ohos/curl**) and **har1** (**@ohos/curl1**). The .so files in these HAR packages are listed below. Since both packages contain a file named **libcurl.so**, use **includePattern** to specify the **libcurl.so** file to be packaged, while using **excludePattern** to exclude any unwanted products.
  ```
  // Directory structure of har (@ohos/curl)
  └── har
      └── libs
          └── x86_64
              └── libcurl.so
              └── libcurl1.so
          └── arm64-v8a
              └── libcurl2.so
              └── libcurl3.so
              └── libcurl4.so
  // Directory structure of har1 (@ohos/curl1)
  └── har1
      └── libs
          └── x86_64
              └── libcurl.so
  // build-profile.json5
  {
    buildOption: {
      nativeLib: {
        filter: {
          select: [ // The priority of select is higher than excludes, pickFirsts, and other configuration items.
            {
              package: "@ohos/curl", // Package name
              version: "1.3.5", // Package version
              excludePattern: ['**/arm64-v8a/**'],    // Exclude all .so files in the arm64-v8a directory of har.
            },
            {
              package: "@ohos/curl1", // Package name
              version: "1.3.5", // Package version
              includePattern: ['**/x86_64/libcurl.so'],  // Specify the libcurl.so file in har1 for packaging (duplicate files exist).
              // include: ["libcurl.so"]  // Specify the libcurl.so file in har1 for packaging (duplicate files exist).
            },
          ]
        }
      }
    }
  }
  // Directory structure of the HAP after packaging
  └── entry-default.hap
      └── libs
          └── x86_64
              └── libcurl.so    // From har1
              └── libcurl1.so   // From har
  ```
  **Example 2**: The HAR package contains multiple .so files, and **libcurl1.so** and **libcurl2.so** need to be packaged.
  ```
  // Directory structure of har (@ohos/curl)
  └── libs
      └── arm64-v8a
          └── libcurl.so
          └── libcurl1.so
          └── libcurl2.so
  // build-profile.json5
  {
    buildOption: {
      nativeLib: {
        filter: {
          select: [  // The priority of select is higher than excludes, pickFirsts, and other configuration items.
            {
              package: "@ohos/curl", // Package name
              version: "1.3.5", // Package version
              includePattern: [],
              excludePattern: ['**/arm64-v8a/!(*(libcurl1|libcurl2).so*)'], // Package the libcurl1.so and libcurl2.so files in the arm64-v8a directory.
              // include: [],
              // exclude: ["libcurl.so"] // Package the libcurl1.so and libcurl2.so files in the arm64-v8a directory.
            }
          ]
        }
      }
    }
  }
  ```

#### debugSymbol

Symbol table and debugging information to be removed from the .so file.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| strip | Boolean | Optional | Whether to remove the symbol table and debugging information from the .so file. **true** (default): removed**false**: not removed NOTE: Since DevEco Studio NEXT Developer Beta2 (5.0.3.502), the default value is changed from **false** to **true**. |
| exclude | String array | Optional | .so files to exclude. The regular expression format is supported. If **strip** is set to **true**, the matched .so files are not stripped.If **strip** is set to **false**, only the matched .so files are stripped. |

#### librariesInfo

Dependency propagation information of the .so file. This field is only applicable to the module-level **build-profile.json5** file.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| name | String | Mandatory | Name of the .so library of the module. |
| linkLibraries | String array | Mandatory | Dependency information of the .so library, in the format "Dependency package name::Dependency .so name". |

To declare the dependency relationships between libraries, for example, if **entry** depends on **curl**, you can configure **librariesInfo** in the **build-profile.json5** file of the module:

```
"buildOption": {
  "nativeLib": {
    "librariesInfo": [
      {
        "name": "libentry.so",
        "linkLibraries": ["curl::curl"]
      }
    ]
  }
}
```

When other modules depend on the module that has declared dependency propagation and use **libentry.so**, **libentry.so** will add the **curl::curl** dependency to the **INTERFACE_LINK_LIBRARIES** parameter; you do not need to pay attention to its dependencies.

```
add_library(library::library SHARED IMPORTED)
set_target_properties(library::library PROPERTIES
    IMPORTED_LOCATION "/path/to/file"
    INTERFACE_LINK_LIBRARIES "curl::curl")
```

#### Configuration Example

Example of module-level **build-profile.json5**

```
{
  "buildOptionSet": [
    {
      "name": "release",
      "arkOptions": {
        "obfuscation": {
          "ruleOptions": {
            "enable": true,
            "files": [
              "./obfuscation-rules.txt"
            ]
          }
        }
      },
      "externalNativeOptions": {
        "path": "./src/main/cpp/CMakeLists.txt", // Path of the custom CMakeLists.txt file. It is a relative path starting from the root directory of the module.
        "arguments": ["-DCMAKE_BUILD_TYPE=Debug"], // Custom arguments to pass to CMake. For details about the build arguments, see the official CMake documentation. These arguments will override the default ones with the same names.
        "cppFlags": "-g", // Custom C++ flag.
        "abiFilters": ["arm64-v8a"] // Target architecture. Default: arm64-v8a.
      },
      "nativeLib": {
        "debugSymbol": { // Configuration for stripping the symbol tables and debugging information from .so files of C++ build products.
          "strip": true, // Perform stripping.
          "exclude": [] // Regular expression to use for exclusions from the strip scope.
        },
        "filter": { // Configuration for packing .so files into the app bundle.
          "include": [
            "arm64-v8a/lib1.bin", // Package all .bin files named lib1.
            "arm64-v8a/.bin/*.so", // Package all .so files in the .bin directory.
            "**/*" // Package all files in the libs directory of the module.
          ], 
          "excludes": [ // .so files to exclude. You can use this option to reduce the package size.
            "**/3.so", // Exclude all .so files whose names are 3.
            "**/x86_64/*.so" // Exclude all .so files of the x86_64 architecture.
          ], 
          "pickFirsts": ["**/1.so"], // Pack the .so file with the highest priority based on the priority of the .so files.
          "pickLasts": ["**/2.so"], // Pack the .so file with the lowest priority based on the priority of the .so files.
          "enableOverride": true, // Allow the .so file with a higher priority to overwrite the .so file with a lower priority when these files have the same name.
        },
        "headerPath": "./src/main/cpp/include", // File that declares the C/C++ interfaces shared by the module.
        "librariesInfo":[
          {
             "name": "libentry.so",
             "linkLibraries": ["curl::curl"]
          }
        ]
      },
    },
  ],
}
```
