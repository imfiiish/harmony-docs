---
title: "How do I modify some source code for third-party SDK customization?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-192
fileName: faqs-compiling-and-building-192
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-11-20 03:44:06"
---
# How do I modify some source code for third-party SDK customization?

**Question**

The SDK user needs to customize features on the SDK, while the SDK provider only wants to provide the SDK and some source code files. The SDK user modifies some source code files and replaces the modified part during compilation.

**Answer**

Since DevEco Studio 6.0.2 Beta1, the capability to replace certain files in ABC files has been provided, which supports compiling customized files and replacing files of the same name compiled in the third-party SDK.

The capability is used as follows:

**SDK provider**:

Provide the SDK (that is, the [bytecode HAR package](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section16598338112415)) and the source code files of the part to be modified.

**SDK user**:

Add a new

Static Library

module (module A). Ensure that module A has the same

packageName

and

moduleName

(the

name

fields in

oh-package.json5

and

module.json5

) as the provider's SDK. Delete the source code file

MainPage.ets

from module A. Copy all declaration files, source code files to be modified, ABC files, and resource-related files from the provider's SDK to module A, as shown below.

1. Source code:
  1. Declaration file: Copy the src/main/ets directory to module A and preserve the original directory structure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/Enslfo-QRSWctniQGcyhgw/en-us_image_0000002622844189.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E311329BF9823DFB7323472A3D2179DFA726867771386A78CF98E71183238F4)
  2. Source code to be modified: Add the source code files to be modified based on the directory levels in the provider's SDK, and ensure that the directory structure is the same as that of the provider.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/RWAc105nQmirzkvs3_VMqg/en-us_image_0000002622844191.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F4DA8A2629593AD76072280CFB0DB5A57BEFE421C5B3842B89A6B0BF0159E50)
2. Resource file:
  Use the **resources** directory in the provider's SDK to overwrite the **resources** directory in module A.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/TeTHwVKGRT22a1m9GrbzcA/en-us_image_0000002622684327.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7B2763FDB3081C02B39CFDD16FE55EE53A0A07CBAED8982E91C71BD2CF3DCB0)
3. Configuration file:
  1. Copy the dependency configuration (dependencies field in oh-package.json5 of module A) of the provider's SDK to the dependency configuration of module A.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/7AkG0_JWQ0uIPIyZ19eRHQ/en-us_image_0000002592204754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=61847296BB8C52D6188C9CEA4E99CD87E0ACFAB2F7A54A30107ACF12888D5CA6)
  2. To modify the srcEntry file of the ability, copy the ability field in the module.json file of the provider's SDK to abilities in the module.json5 file of module A.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/SDMJBMV9QruK7NgaqYD-zg/en-us_image_0000002622684325.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ACC2E9FF436EC02055B576906DD7057D40633903EF66D3A0151188B94653722)
4. ABC file:
  Copy the **modules.abc** file from the provider's product to the directory of module A. In the module-level **build-profile.json5** file, add **customizedOptions** to the **buildOption->packingOptions** field and add the **basePackage** field to specify the location of the ABC file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/sNiW3fC3RKiLiTeJiNNREA/en-us_image_0000002592204756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6C3741DCA360E76A4EBD694C15050F9CF241A549DC89D784E8CE2426FC520B6)
  ```
  "buildOption": {
      "packingOptions": {
        "customizedOptions": {
          "basePackage": "./basePackage/modules.abc" //Relative path
        }
      }
    },
  ```
5. After the code is modified, choose Build > Make Module 'xxx' to compile the module.

**Constraints (for the SDK user):**

1. Do not set ohos.compile.lib.entryfile under properties in the hvigor-config.json5 file to false.
2. The file names, resource names, and method names copied from the provider can be added but cannot be modified or deleted.
3. If other modules in the project reference the provider's SDK, you need to configure the overrides in the project-level oh-package.json5 file to use the local dependency mode.
4. The configuration files (including oh-package.json5 and module.json5) of module A cannot be modified.
5. The C++ source code cannot be modified or replaced.
6. Only the source code of the HAR can be modified. The source code of the HAP and HSP cannot be modified or replaced.
7. The obfuscation rules of module A must inherit those in the provider's SDK. It is recommended that obfuscation be disabled for the provider's SDK. If obfuscation is enabled, perform the following operations:
  1. Add MainPage as well as the names of the files to be modified to the obfuscation trustlist.
  2. Add the automatically generated file moduleInfo.ts and its parent directory to the trustlist.
8. After the SDK customization feature is enabled, the source code directory will be traversed and the .d.ets and .d.ts files will be packed into the HAR product. Do not store important information in the .d.ets and .d.ts files.
