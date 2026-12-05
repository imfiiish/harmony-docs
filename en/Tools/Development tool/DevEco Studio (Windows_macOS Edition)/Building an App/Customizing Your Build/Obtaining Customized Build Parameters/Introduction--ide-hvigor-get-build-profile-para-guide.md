---
title: "Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-guide
fileName: ide-hvigor-get-build-profile-para-guide
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Customizing Your Build > Obtaining Customized Build Parameters"
updated: "2026-12-03 06:51:17"
---
# Introduction

During the build, hvigor generates the **BuildProfile** class for you to obtain build parameters. You can also add custom fields through **buildProfileFields** in **build-profile.json5** to access these custom parameters during runtime.

#### Usage

**buildProfileFields** has a hierarchy of precedence that determines which configuration takes priority when there are overlapping settings. The order of precedence, from highest to lowest, is as follows: module-level **target** > module-level **buildOptionSet** > module-level **buildOption** > project-level **product** > project-level **buildModeSet**

#### Obtaining Build Parameters During HAP/HSP Running

#### Generating the BuildProfile Class File

Currently, the **BuildProfile** class file can be generated in the following ways:

- Select the module for build and choose Build > Generate Build Profile ${moduleName} on the menu bar.
- Choose Build > Build Hap(s)/APP(s) > Build Hap(s) or Build > Build Hap(s)/APP(s) > Build APP(s) on the menu bar.
- Run the following command on the Terminal page:
  ```
  hvigorw GenerateBuildProfile
  ```

The **BuildProfile.ets** file is generated in **${moduleName} / build / ${productName} / generated / profile / ${targetName}**. The following is an example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/2Ac4cU3iQQKrTJ7SXg_mGA/en-us_image_0000002821823515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0593B733A7FB3F8A8B53A910723EA3E9888B5A9B400F7CFBB73A6DE974F7F0A)

#### Obtaining Build Parameters from Code

After the

BuildProfile

class file is generated, you can import it to the code with the following statement, where

packageName

indicates the value of the

name

field in the module-level

oh-package.json5

file:

```
import BuildProfile from '${packageName}/BuildProfile';
```

With usage of an HSP, you might encounter compilation errors when using **import BuildProfile from 'BuildProfile'** in a cross-package integration scenario. To avoid such issues, you are advised to use **import BuildProfile from '${packageName}/BuildProfile'**.

Run the following command to obtain build parameters:

```
@State message: string = BuildProfile.BUNDLE_NAME;
```

#### Default Parameters

When generating the **BuildProfile** class file, hvigor also generates some default parameters based on the configuration information of the current project. You can directly use the default parameters in the code.

| Name | Type | Description |
| --- | --- | --- |
| BUNDLE_NAME | string | Bundle name. |
| BUNDLE_TYPE | string | Bundle type. |
| VERSION_CODE | number | Version code of the application, which is the internal version number. |
| VERSION_NAME | string | Version number of the app, which is shown to users. |
| TARGET_NAME | string | Target name. |
| PRODUCT_NAME | string | Product name. |
| BUILD_MODE_NAME | string | Build mode. |
| DEBUG | boolean | Whether the app can be debugged. |

#### Customizing Parameters

You can add customized parameters to the module-level **build-profile.json5** file and use them in the code after the **BuildProfile** class file is generated.

Parameter customization can be implemented by adding **buildProfileFields** to the **arkOptions** child node under **buildOption**, **buildOptionSet**, or **targets** nodes. Customized parameters are configured in a key-value pair format. The value type can only be **number**, **string**, or **boolean**.

The following is a configuration example.

```
{
  "apiType": "stageMode",
  "buildOption": {
    "arkOptions": {
      "buildProfileFields": {
        "data": "Data",
      }
    }
  },
  "buildOptionSet": [
    {
      "name": "release",
      "arkOptions": {
        "buildProfileFields": {
          "buildOptionSetData": "BuildOptionSetDataRelease",
          "data": "DataRelease"
        }
      }
    },
    {
      "name": "debug",
      "arkOptions": {
        "buildProfileFields": {
          "buildOptionSetData": "BuildOptionSetDataDebug",
          "data": "DataDebug"
        }
      }
    }
  ],
  "targets": [
    {
      "name": "default",
      "config": {
        "buildOption": {
          "arkOptions": {
            "buildProfileFields": {
              "targetData": "TargetData",
              "data": "DataTargetDefault"
            }
          }
        }
      }
    },
    {
      "name": "default1",
      "config": {
        "buildOption": {
          "arkOptions": {
            "buildProfileFields": {
              "targetData": "TargetData1",
              "data": "DataTargetDefault1"
            }
          }
        }
      }
    },
    {
      "name": "ohosTest",
    }
  ]
}
```

#### Obtaining Build Parameters During HAR Running

#### Generating the BuildProfile Class File

Currently, the **BuildProfile** class file can be generated in the following ways:

- Select the module for build and choose Build > Generate Build Profile ${moduleName} on the menu bar.
- Select the module for build and choose Build > Make Module ${moduleName} on the menu bar.
- Run the following command on the Terminal page:
  ```
  hvigorw GenerateBuildProfile
  ```

The **BuildProfile.ets** file is generated in the root directory of the module. You can ignore this file by adding it to the **.gitignore** file. The following is an example of the **BuildProfile.ets** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/p3PdM5wERQaMeIm_Uo6zJQ/en-us_image_0000002793023564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1D374ED63061752B0D070987DECEE7C513B2820A83DAAE8AE86952AB32B649D)

#### Obtaining Build Parameters from Code

After the **BuildProfile** class file is generated, you can import the file through a relative path in the code. For example, run the following command to import the class file to the **Index.ets** file of the HAR module:

```
import BuildProfile from './BuildProfile';
```

Then, run the following command to obtain build parameters:

```
const HAR_VERSION: string = BuildProfile.HAR_VERSION;
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/QbwODebWSze3luewAAPO2g/en-us_image_0000002821743507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=59E57A99320094A10269D758F718215C2B390CDB938A740EC9A693C88CAD5F4F)

#### Default Parameters

When generating the **BuildProfile** class file, hvigor also generates some default parameters based on the configuration information of the current project. You can directly use the default parameters in the code.

| Name | Type | Description |
| --- | --- | --- |
| HAR_VERSION | string | HAR version number. |
| BUILD_MODE_NAME | string | Build mode. |
| DEBUG | boolean | Whether the app can be debugged. |
| TARGET_NAME | string | Target name. |

#### Customizing Parameters

You can add customized parameters to the module-level **build-profile.json5** file and use them in the code after the **BuildProfile** class file is generated.

Parameter customization can be implemented by adding **buildProfileFields** to **arkOptions** under the **buildOption** or **buildOptionSet** node. Customized parameters are configured in a key-value pair format. The value type can only be **number**, **string**, or **boolean**.

The following is a configuration example.

```
{
  "apiType": "stageMode",
  "buildOption": {
    "arkOptions": {
      "buildProfileFields": {
        "data": "Data",
      }
    }
  },
  "buildOptionSet": [
    {
      "name": "release",
      "arkOptions": {
        "buildProfileFields": {
          "buildOptionSetData": "BuildOptionSetDataRelease",
          "data": "DataRelease"
        }
      }
    },
    {
      "name": "debug",
      "arkOptions": {
        "buildProfileFields": {
          "buildOptionSetData": "BuildOptionSetDataDebug",
          "data": "DataDebug"
        }
      }
    }
  ],
  "targets": [
    {
      "name": "default",
    }
  ]
}
```

#### Configuring Customized Build Parameters at the Project Level

After you add customized parameters to the project-level **build-profile.json5** file, they will be automatically generated in the **BuildProfile** class files of all modules for use in code.

Parameter customization can be implemented by adding **buildProfileFields** to **arkOptions** under **buildOption** in **buildModeSet** of project-level products. Customized parameters are configured in a key-value pair format. The value type can only be **number**, **string**, or **boolean**.

The following is a configuration example.

```
{
  "app": {
    "products": [
      {
        "name": "default",
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1",
        "runtimeOS": "HarmonyOS",
        "buildOption": {
          "arkOptions": {
            "buildProfileFields": {
              "productValue": "defaultValue"
            }
          }
        }
      }
    ],
    "buildModeSet": [
      {
        "name": "debug",
        "buildOption": {
          "arkOptions": {
            "buildProfileFields": {
              "productBuildModeValue": "debugValue"
            }
          }
        }
      },
      {
        "name": "release"
      }
    ]
  },
  "modules": [
    {
      "name": "entry",
      "srcPath": "./entry",
      "targets": [
        {
          "name": "default",
          "applyToProducts": [
            "default"
          ]
        }
      ]
    }
  ]
}
```
