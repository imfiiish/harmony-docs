---
title: "Building a HAR"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har
fileName: ide-hvigor-build-har
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Configuring Your Build"
updated: "2026-12-03 06:51:02"
---
# Building a HAR

In DevEco Studio, you can build a HAR in debug, release, or custom modes.

HAR products are available in three formats: source code, JavaScript intermediate code, and bytecode.

Since DevEco Studio NEXT Beta1 (5.0.3.800), the default HAR product format is bytecode for improved security.

#### Constraints

When building a HAR, avoid referencing local modules, as this may cause installation failures in other modules that depend on the HAR. If an installation failure occurs, update the [overrides](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-oh-package-json5#section13977152601510) settings in the **oh-package.json5** file of the project.

#### Creating a HAR

1. Create a project of API version 10 or later in the stage model. In the created project, create a module using the **Static Library** template. For details about how to create a module, see [Adding and Deleting a Module](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-add-new-module).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/3JjK3-arSRiDpHgJvjQDQQ/en-us_image_0000002793023164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F82CD036D95645396E484AB6498EFDBA0C068EBFFDBD8E1AFA16E60E38DF19B6)
2. Write code.
  ```
    library  // HAR root directory
    ├─libs  // Native libraries referenced, generally .so files
    └─src
    │   └─main
    │     ├─cpp
    │     │  ├─types  // Native interfaces exposed
    │     │  │  └─liblibrary  
    │     │  │      ├─index.d.ts
    │     │  │      └─oh-package.json5 
    │     │  ├─CMakeLists.txt  // CMake configuration file
    │     │  └─napi_init.cpp  // C++ source code file
    │     └─ets  // ArkTS source code
    │     │  └─components
    │     │     └─MainPage.ets
    │     ├─resources  // Resource files, such as images, multimedia files, and string files
    │     └─module.json5  // Module configuration file, including the current HAR configuration
    ├─build-profile.json5  // Configuration file for Hvigor-based builds, including build options
    ├─hvigorfile.ts  // Hvigor build script file, including plugins and custom tasks for building the current module
    ├─Index.ets  // Entry file of the HAR, generally serving as the export entry to define functions and components exposed by the HAR
    └─oh-package.json5  // HAR description file, which defines the basic information and dependencies of the HAR
  ```
3. In the **oh-package.json5** file, define the **main** field to specify the entry of the exported files. If the **main** field is not defined, the **Index.ets** file in the current directory is used as the entry point file by default. Files are searched in the sequence of .ets > .ts > .js. In the following example, the entry point file is set to **ets/components/MainPage.ets**:
  ```
  {
    "main": "./src/main/ets/components/MainPage.ets",
  }
  ```

#### Building a Bytecode HAR

A bytecode HAR contains the .abc bytecode file, resource files, configuration file, readme, changelog, and license file. It provides higher security for publication to the ohpm repository.

Since a bytecode HAR contains compiled .abc bytecode, syntax checks and recompilation for this HAR are skipped during the build process when it is depended on by other app modules (HAPs or HSPs). Compared with source code HARs, bytecode HARs can effectively improve the build efficiency of app modules, enhance security, and reduce the risk of code leakage.

Building bytecode HARs, which are in binary format, takes more time than building non-bytecode HARs.

#### Benefits

- Bytecode HARs protect against code leakage and make it harder for others to reverse-engineer your code.

- Integrating bytecode HARs developed with ArkTS/TS into HAPs or HSPs speeds up syntax checking and conversion, improving overall build performance.
- Bytecode HARs reduce the node process overhead during compilation, minimizing memory usage.
- HARs generated in the JS language using other code generation tools can be built into bytecode HARs. When integrated into HAPs or HSPs, these bytecode HARs reduce the number of files and code processed during compilation, thereby lowering memory usage and improving build performance.

#### When to Use

Technically, all source code HARs can be switched to bytecode HARs can be converted to bytecode HARs in any order. However, due to the characteristics of bytecode HAR compilation and integration, converting to bytecode HARs in recommended scenarios or sequences may yield better performance and memory benefits. Here are the recommended scenarios for converting to bytecode HARs:

- For external SDK vendors and in high-security scenarios, using bytecode HARs helps reduce the risk of source code leakage.
- In multi-repo development, publishing dependent HARs as bytecode HARs streamlines the build process (HAP) of the main project.
- In mono-repo development, if your project includes large single code files or a significant amount of code generated by tools for second-party or third-party SDKs (HARs) written in ArkTS, TS, or JS, consider converting these HARs to bytecode HARs.
- In memory-intensive scenarios, converting to bytecode HARs can help reduce memory usage.
- For HARs written in ArkTS, TS, or JS that are at the lower levels of the dependency chain (leaf nodes) with minimal source code dependencies, converting these to bytecode HARs can yield significant benefits.

#### Constraints

- The dependencies used by the bytecode HAR must be configured under dependencies or dynamicDependencies in the oh-package.json5 file of the current module. Otherwise, a runtime error may occur when the bytecode HAR is integrated. If an error occurs, you can configure ohos.byteCodeHar.integratedOptimization in hvigor-config.json5 and recompile the module. For details, see Compilation Behavior Differences.
- The dependency name specified in the oh-package.json5 file of the bytecode HAR must match the package name specified in the oh-package.json5 file of the corresponding dependency package.
- If your project depends on any bytecode HAR, set useNormalizedOHMUrl in the build-profile.json5 file of the project to true.
- When a HAP, an HSP, or a HAR depends on a bytecode HAR, the dependency name specified in the oh-package.json5 file of the HAP/HSP/HAR must match the name specified in the oh-package.json5 file of the bytecode HAR.
- To import a bytecode HAR in HAP, HSP, or HAR code, you must make sure the dependency name (**yyy**) specified in the import *xxx* from '*yyy*' statement must match the name specified in the oh-package.json5 file of the current module exactly, including capitalization.
- When a bytecode HAR is used as a dependency, its compatibleSdkVersion must not be higher than the project's compatibleSdkVersion.

#### Procedure

1. Set **useNormalizedOHMUrl** in the project-level **build-profile.json5** file to **true**.
  Since DevEco Studio NEXT Beta1 (5.0.3.800), the default value of **useNormalizedOHMUrl** and **byteCodeHar** is **true**, and therefore, you can skip steps 1 and 2.
  ```
  {
    "app": {
      "products": [
        {
           "buildOption": {
             "strictMode": {
               "useNormalizedOHMUrl": true
             }
           }
        }
      ]
    }
  }
  ```
2. Set **byteCodeHar** in the **build-profile.json5** file of the HAR to **true**.
  ```
  {
    "buildOption": {
      "arkOptions": {
        "byteCodeHar": true
      }
    }
  }
  ```
3. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/SoYA8BUERCy2KXZJzbZz-A/en-us_image_0000002793023158.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8E038EAB9B93818F25A29CF8F1FB332F6617E7509EE616BF5AF04018F759E7C) in the upper right corner and set **Build Mode** to **<Default>**. This setting automatically switches between release mode for App Packs and debug mode for HAPs, HSPs, or HARs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/-00qvze-QvGVxGLL60tUIQ/en-us_image_0000002821823115.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=36F66C4C897B4A85FD02C06E5A01DA797C0E1722482E750B4663FF4F556F7E36)
4. (Optional) To protect code assets in release build mode, enable obfuscation as follows: In the module-level **build-profile.json5** file, set the **enable** field under **obfuscation/ruleOptions** in the **buildOptionSet** configuration for **release** to **true**. For details about obfuscation and related rules, see [Code Obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation).
  ```
  {
    "apiType": "stageMode",
    "buildOption": {
    },
    "buildOptionSet": [
      {
        "name": "release",
        "arkOptions": {
          // Obfuscation parameters
          "obfuscation": {
            "ruleOptions": {
              // true means to enable obfuscation, and false means the opposite. The default value is false since version 5.0.3.600.
              "enable": true,
              // Obfuscation rule files
              "files": [
                "./obfuscation-rules.txt"
              ]
            },
            // Specify the obfuscation configuration file to be used for building the library or a project that depends on the library.
            "consumerFiles": [
              "./consumer-rules.txt"
            ]
          }
        },
      },
    ],
    "targets": [
      {
        "name": "default"
      }
    ]
  }
  ```
5. (Optional) To customize the files packed into the HAR product, open the **build-profile.json5** file of the HAR module and configure the **include** or **exclude** field using glob patterns supported.
  ```
  "buildOption": {
    "packingOptions": {
      "asset": {
        "include": ["./src/router.json5","router.json5"],    // Specify the files to be included in the HAR product.
        "exclude": ["./config/*"]     // Specify the files to be excluded from the HAR product.
      }
    }
  }
  ```
  - The following directories are still excluded from the HAR product even when listed in the include field: node_modules, oh_modules, .preview, build, .cxx, and .test.
  - The oh-package.json5 file is still included in the HAR product even when listed in the exclude field.
6. Select the root directory of the HAR and choose **Build** > **Make Module '<*module-name*>'** to start building.
  If the **version** field in the module-level **oh-package.json5** file of the HAR package is modified, choose **Build** > **Clean Project** in DevEco Studio and then perform a full rebuild.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/APImjFTBRiaXzlU0LVRqKg/en-us_image_0000002792863198.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEAEAE6A455E261ED32B58988A940DEBD3D04A7BE323DC6D2DA6AECE4B7DB018)
  After the build is complete, the .har file is generated in the **build** folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/issMkzdKRgGHn7NXyVZyUw/en-us_image_0000002793023170.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FAD6EEC4CCF85285E6442C29F2D784005D7C95291AF1508F13B32592CE31B7E)
  After the .har file is decompressed, its structure is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/9DRRtMD7Qz6KHVt91AnMdg/en-us_image_0000002821743127.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D5E3B84C8AB7509C7FD3F1220C6BE2621663178DF66AC5C757F0942E051B2DA)

#### Building a Source Code HAR

#### Building in Debug Mode

In debug mode, the build product is a HAR package containing source code, resource files, and configuration files, which facilitates local debugging. The package does not contain files from **build**, **node_modules**, **oh_modules**, **.cxx**, **.preview**, **.hvigor**, **.gitignore**, **.ohpmignore**, files configured in **.gitignore** or **.ohpmignore**, and the **CMakeLists.txt** file from C++ projects.

- The source code HAR package contains source code. Exercise caution when distributing the package to prevent source code leakage.
- For a native project, the native build product in debug mode does not contain debugging information or symbol tables. For details about how to debug the product, see Debugging Third-Party Code.
- Since version 5.0.3.403, using relative paths to reference code files across modules is not recommended. If a historical project has such a cross-module reference, a warning will be reported. In this case, move the referenced file to the current module and rebuild.
- Since version 5.0.3.403, HAR builds in both debug and release modes follow the same syntax validation rules. If historical projects have ArkTS syntax errors, modify the code according to the error messages to comply with ArkTS specifications.

1. Set **byteCodeHar** in the **build-profile.json5** file of the HAR to **false**.
  ```
  {
    "buildOption": {
      "arkOptions": {
        "byteCodeHar": false
      }
    }
  }
  ```
  In versions earlier than DevEco Studio NEXT Beta1 (5.0.3.800), where the default value of **byteCodeHar** in the module-level **build-profile.json5** file is **false**, you can skip this step.
2. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/PdMxYRayQBimTMHDPfsCXw/en-us_image_0000002793023172.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3414A31984A01F65D0902C0A03FC7733F48145AB237C0F392192011755286C0) in the upper right corner, and set **Build Mode** to **debug**. The default build mode is **<Default>**, which uses release mode when building App Packs and debug mode when building HAPs, HSPs, or HARs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/oPtaQRE0SCqwKPTp5nZGwg/en-us_image_0000002821743111.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D668F068D12D53B1F5A929299264DD816CCDAECB961EE2FB06B604AB53D38AB)
3. (Optional) To exclude certain source files or folders from the HAR product, create an .ohpmignore file in the module directory and list the files or folders to be excluded, or add them to the existing .gitignore file in the module directory. The .ohpmignore file supports regular expressions, and the .gitignore file supports glob patterns. DevEco Studio will then skip the specified files and folders during the build process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/rY8S9govSJijHL6B9yFFNg/en-us_image_0000002792863222.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=40DE2B9A38952F706271B5F1BA641328990D119C030B1BA35AF7305F75EE45D7)
4. (Optional) To customize the files packed into the HAR product, open the **build-profile.json5** file of the HAR module and configure the **include** or **exclude** field using glob patterns supported. After the **include** or **exclude** field is configured, the **.gitignore** and **.ohpmignore** files do not take effect.
  ```
  "buildOption": {
    "packingOptions": {
      "asset": {
        "include": ["./src/router.json5","router.json5"],    // Specify the files to be included in the HAR product.
        "exclude": ["./config/*"]     // Specify the files to be excluded from the HAR product.
      }
    }
  }
  ```
  - The following directories are still excluded from the HAR product even when listed in the include field: node_modules, oh_modules, .preview, build, .cxx, and .test.
  - The oh-package.json5 file is still included in the HAR product even when listed in the exclude field.
5. Select the root directory of the HAR and choose **Build** > **Make Module '<*module-name*>'** to start building.
  If the **version** field in the module-level **oh-package.json5** file of the HAR package is modified, choose **Build** > **Clean Project** in DevEco Studio and then perform a full rebuild.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/GAJRUQD0QFON2QqLVK7B4w/en-us_image_0000002821743129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF1592DBD7C4946C5EFF13C479910EB181029C79BE26E871CAF4822C5AA8E302)
  After the build is complete, the .har file is generated in the **build** folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/npG-ZrppQnSDGd6DJuW8ag/en-us_image_0000002821823123.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D469113DBBF5470CDF0EC9F4CA9C57CBAB79BB0F0D26114AE56A1DD6AB7ADDBA)
  After the .har file is decompressed, its structure is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/2zO97XvES-qpLSc75pE6YA/en-us_image_0000002821823111.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C09F5738E3824F80F5DB5406C23ACAC438FF1A1EE3149B2D9ECF997085B3830F)

#### Building in Release Mode

Since DevEco Studio NEXT Developer Beta3 (5.0.3.600), obfuscation is disabled by default, in which case the build product in release mode is the same as [in debug mode](#section197792874110).

To protect code assets, code obfuscation is recommended. When this feature is enabled, the build product is a JavaScript intermediate code HAR, which contains the obfuscated JavaScript intermediate code file, resource files, configuration file, readme, changelog, and license file. The type of HAR can be published to the ohpm repository.

1. Set **byteCodeHar** in the **build-profile.json5** file of the HAR to **false**.
  ```
  {
    "buildOption": {
      "arkOptions": {
        "byteCodeHar": false
      }
    }
  }
  ```
  In versions earlier than DevEco Studio NEXT Beta1 (5.0.3.800), where the default value of **byteCodeHar** in the module-level **build-profile.json5** file is **false**, you can skip this step.
2. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/rhFPyWGpTZiAduNLAMKSXA/en-us_image_0000002821743135.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE1C8081A06590F36917AE68536DD0DE6C8BB52834F9FC370FBB9DF2D2D06057) in the upper right corner, and set **Build Mode** to **release**. The default build mode is **<Default>**, which automatically switches between release mode for App Packs and debug mode for HAPs, HSPs, or HARs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/QyZYKRG6ToCvu3yRmojDBA/en-us_image_0000002821823137.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6D15C3252C00D6FCE91CDB1C5D7DEC03431EBAD6D14A512F0D2DB82110D885F)
3. To protect code assets, enable obfuscation as follows: In the module-level **build-profile.json5** file, set the **enable** field under **obfuscation/ruleOptions** in the **buildOptionSet** configuration for **release** ([build mode](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section192461528194916)) to **true**. For details about obfuscation and related rules, see [Code Obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation).
  ```
  {
    "apiType": "stageMode",
    "buildOption": {
    },
    "buildOptionSet": [
      {
        "name": "release",
        "arkOptions": {
          // Obfuscation parameters
          "obfuscation": {
            "ruleOptions": {
              // true means to enable obfuscation, and false means the opposite. The default value is false since version 5.0.3.600.
              "enable": true,
              // Obfuscation rule files
              "files": [
                "./obfuscation-rules.txt"
              ]
            },
            // Specify the obfuscation configuration file to be used for building the library or a project that depends on the library.
            "consumerFiles": [
              "./consumer-rules.txt"
            ]
          }
        },
      },
    ],
    "targets": [
      {
        "name": "default"
      }
    ]
  }
  ```
4. (Optional) To customize the files packed into the HAR product, open the **build-profile.json5** file of the HAR module and configure the **include** or **exclude** field using glob patterns supported.
  ```
  "buildOption": {
    "packingOptions": {
      "asset": {
        "include": ["./src/router.json5","router.json5"],    // Specify the files to be included in the HAR product.
        "exclude": ["./config/*"]     // Specify the files to be excluded from the HAR product.
      }
    }
  }
  ```
  - The following directories are still excluded from the HAR product even when listed in the include field: node_modules, oh_modules, .preview, build, .cxx, and .test.
  - The oh-package.json5 file is still included in the HAR product even when listed in the exclude field.
5. Select the root directory of the HAR and choose **Build** > **Make Module '<*module-name*>'** to start building.
  If the **version** field in the module-level **oh-package.json5** file of the HAR package is modified, choose **Build** > **Clean Project** in DevEco Studio and then perform a full rebuild.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/3WpUNll_R5KIR7E3axRNOw/en-us_image_0000002821823121.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=03CA8DA32752E132873A6FA9AA3F7E4AB9FEACD8B594591A0EF536D8D862213F)
  After the build is complete, the .har file is generated in the **build** folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/G1_NMKEbTdCJlGG5H-DP7g/en-us_image_0000002792863220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFC56CC67B3D4BEEC3DAAB609330806B3878310BE9FB42604FDDB7C393FE8806)
  After the .har file is decompressed, its structure is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/fpxzGNj_Txatp_LIhaA5kQ/en-us_image_0000002821823117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CDBBDD3E87BBCBA853426FCB2326CB3D11B4CE24FF454F72C4A7181793C8936)

#### Signing a HAR

You can sign a HAR during the build process,

1. This feature is supported only when **compatibleSdkVersion** is **5.0.0(12)** or higher.

2. To use this feature, ensure that the daemon is enabled for the current project: Choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Build, Execution, Deployment** > **Build Tools** > **Hvigor** and select **Enable the Daemon for tasks**.

1. In **hvigor-config.json5**, enable the feature for building a signed HAR:
  ```
  {
    "properties": {
      "ohos.sign.har": true
    }
  }
  ```
2. Configure the project's signature information. For details, see [Configuring Signature Information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section793484619307).
3. Select the root directory of the HAR and choose **Build** > **Make Module '<*module-name*>'** to start building.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/jJQ3NrhoS8qucm_-6DAwug/en-us_image_0000002821823125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3DF06EBD32D8D5F57CF4775C6F4EE23ECCBB8062C84452F09839E2C1086E7F9)
  After the build is complete, the signed .har file is generated in the **build** folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/zK5kXTSDTUKXg4qSwshhXQ/en-us_image_0000002821823105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3C78AF9A85AA20F8D9C3C254BB74F03A7B74B104789CCF2D83188BD19745FF5)

#### Merging Multiple HARs for Packaging

When releasing an SDK (HAR), SDK vendors sometimes need to hide internal implementation details and dependencies, exposing only necessary APIs. Since version 26.0.0, Hvigor supports merging a bytecode HAR and all its dependencies into a single, self-contained HAR with no external dependencies, ready for direct use.

#### Configuration Method

In the **build-profile.json5** file of the HAR module, configure the **bundle** field to enable multi-HAR merging. The **bundle** field contains **bundledDeclare** and **bundledAllDependencies**, which are enhanced versions of [bundledDependencies](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section8368152412552). **bundle** and **bundledDependencies** are mutually exclusive. Configure only one of them.

```
// build-profile.json5 for the HAR module
"buildOption": {
  "arkOptions": {
    "bundle": {
      "bundledDeclare": true,
      "bundledAllDependencies": true
    }
  }
}
```

| Field | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| bundledDeclare | Boolean | Optional | Whether to generate a bundle declaration file when building a bytecode HAR or HSP. **true**: Enables generation.**false** (default): Disables generation. NOTE: If **bundledDeclare** is set to **true**, only the declaration files of the source code files referenced by the **main** and **oh-exports** fields in the **oh-package.json5** file are generated in the HAR by default. If the **oh-exports** field is not configured, only the declaration file of the source code file referenced by the **main** field is generated. |
| bundledAllDependencies | Boolean | Optional | Whether to bundle all dependencies into the product when building a bytecode HAR. **true**: Bundles all dependencies.**false** (default): Does not bundle all dependencies. |

- bundledAllDependencies bundles all dependencies specified in both dependencies and dynamicDependencies, whereas bundledDependencies bundles only the source code HARs of the dependencies in dependencies and dynamicDependencies.
- When bundledAllDependencies is set to true, HARs configured in devDependencies will not have their resources or .so files bundled.
- When bundledAllDependencies is set to true, bundledDeclare must also be set to true.
- When bundledAllDependencies is set to true and ohos.byteCodeHar.integratedOptimization in the hvigor-config.json5 file is set to true, the resources or .so files belonging to local module dependencies declared in the project-level oh-package.json5 file are not bundled.
- When bundledAllDependencies is set to true, dependencies of the HSP type are not supported.
- When bundledAllDependencies is set to true, any individual dependency that is never invoked will be tree-shaken and not bundled into the final HAR.

#### Usage Effects

The sample code illustrating the effect of the **bundledDeclare** field is as follows:

```
// oh-package.json5
"dependencies": {
  "shop": "1.0.0"
}
```

```
// Index.ets
export { live } from './src/main/ets/components/Live';
export { shop } from 'shop';
```

- When bundledDeclare is not set or is set to false, the declaration file in the compiled bytecode HAR or the HAR generated from HSP compilation is as follows:
  ```
  // Index.d.ets
  export { live } from './src/main/ets/components/Live';
  export { shop } from 'shop';
  ```
- After bundledDeclare is set to true, the declaration file becomes:
  ```
  // Index.d.ets
  export declare function live(game: string): void;
  export declare function shop(product: string): void;
  ```

The sample code illustrating the effect of the

bundledAllDependencies

field (using the

live

module as an example) is as follows:

```
// oh-package.json5
"dependencies": {
  "shop": "1.0.0"
}
```

```
// Index.ets
export { live } from './src/main/ets/components/Live';
export { shop } from 'shop';
```

When **bundledAllDependencies** is set to **true** (in this case, **bundledDeclare** must also be set to **true**), in addition to the **Index.d.ets** file being bundled, the source code of the **shop** dependency is merged into the **modules.abc** file of the **live** module, and the resource files and .so files are also merged and bundled into the **live** package.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/_ICKMC8jQlieB5jFAxMiTQ/en-us_image_0000002793023178.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E68BB9F21DA1D4B63B07A4FFCD728452988372BBED23FD21A5A018CD48F62B6)

When **bundledAllDependencies** is set to **true**, **dependencies** is removed from the **oh-package.json5** file inside the HAR package.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/TI8eiiyeQuievGy7ZIcZOQ/en-us_image_0000002793023176.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F166929F92C0A5766B078024ECAD41773B325003196428F8C5D80E1BC2D18305)

#### Customizing and Modifying Partial Source Code in a Bytecode HAR

When using an SDK, you may want to customize it to meet your specific service requirements. To address this, DevEco Studio 6.0.2 Beta1 and later versions allow you to replace specific files in the .abc file. The SDK provider supplies the SDK (a bytecode HAR package) along with partial source code files. After the SDK consumer modifies these source code files, Hvigor replaces the files with the same names in the SDK during compilation.

#### Constraints

SDK consumers must follow these constraints when modifying source code files:

**Modification scope constraints:**

- For file names, resource names, and method names copied from the SDK provider, adding new items is supported, whereas modifying or deleting existing ones is not supported.
- Modifying and replacing C++ source code is not supported.
- Only source code modification for HARs is supported; modifying and replacing source code for HAPs or HSPs is not supported.

**Project configuration constraints:**

- In the hvigor-config.json5 file, ohos.compile.lib.entryfile under properties cannot be set to true.
- If other modules in the project reference the provider's SDK, you must configure the overrides field in the project-level oh-package.json5 file to switch to the local dependency mode.
- Additional modifications to the configuration files of the HAR module, including oh-package.json5 and module.json5, are not allowed.

**Others:**

- When this feature is used, the source code directory is traversed and .d.ets and .d.ts files are packaged into the HAR package. Do not store important information in .d.ets or .d.ts files.

#### Procedure

**SDK provider**: Provide the SDK (a bytecode HAR package) along with the source code files to be modified.

**SDK consumer**:

Create a new HAR module (module A) whose **packageName** (**name** field in **oh-package.json5**) and **moduleName** (**name** field in **module.json5**) are identical to those of the provider's SDK. Delete the **MainPage.ets** source file from module A, and copy all declaration files, source code files to be modified, .abc files, and resource files from the provider's SDK into module A as detailed below:

1. Source code:
  1. Declaration files: Copy the src/main/ets directory to module A while maintaining its original directory structure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/BXSxESnXRhep7L3E4FJRPw/en-us_image_0000002792863196.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C058D785FA3A678D729F164632F2D5A7D72C140AD9A55BEA8D0C2B5A9A47C5F)
  2. Source code to be modified: Add the source code files to be modified following the directory hierarchy of the provider's SDK, keeping the directory structure consistent with that of the provider.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/3MNVf6N5TtqFzhEaf4XERw/en-us_image_0000002821743131.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=6541438E91E301842DF5BC54C43DC01CD98C0C0C5472DAD025C2ECE43A661D0F)
2. Resource files:
  Overwrite the **resources** directory in module A with the **resources** directory from the provider's SDK.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/xIz2S3JWTXqWs_7DKOvk3Q/en-us_image_0000002793023186.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1B9A1DB70383E4759D8348811980A74B0E02C8BDE1DAF78A09B1A4EEB610856)
3. Configuration files:
  1. Copy the dependency configuration (dependencies field in oh-package.json5) from the provider's SDK to the dependency configuration of module A.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/OZOrmbwnStuloR0jFn83DA/en-us_image_0000002793023168.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2D9717CE254A7B455C1A2F1D5C4DFA2FABFAD4D3DC47BC9AE21442CBEC0E522)
  2. To modify the srcEntry file of an ability, copy the corresponding ability field from module.json in the provider's SDK to abilities in module A's module.json5 file, and then modify the srcEntry file of the ability.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/n2NZKjUOS8qk9NxhEZq8ew/en-us_image_0000002821823101.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2185B9CBD70FC9934E2EB9E4A909185B7903645F71ECB64756339146F581EF93)
4. .abc file:
  Copy the **modules.abc** file from the provider's SDK to the directory of module A, and add the **basePackage** field under **customizedOptions** to module A's **build-profile.json5** file to specify the relative path of the .abc file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/soK5rCASRmqiRJ2t1eIDiw/en-us_image_0000002821743097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=48CC19675536887DE7B4AAF0A5369F5AE20EAFF3A9B9129192A12C25EAD626A7)
  ```
  "buildOption": {
      "packingOptions": {
        "customizedOptions": {
          "basePackage": "./basePackage/modules.abc"   // Relative path
        }
      }
    },
  ```
5. Obfuscation rules:
  The obfuscation rules of module A must inherit those of the provider's SDK. It is recommended that obfuscation be disabled for the provider's SDK. If obfuscation is enabled, configure the following keep options for module A:
  1. Configure keep options for MainPage and the names of the files to be modified.
  2. Configure keep options for the automatically generated intermediate file moduleInfo.ts and its parent directory.
6. After modifying the code, select module A and choose Build > Make Module '*xxx*' from the menu bar to compile the modified bytecode HAR.
