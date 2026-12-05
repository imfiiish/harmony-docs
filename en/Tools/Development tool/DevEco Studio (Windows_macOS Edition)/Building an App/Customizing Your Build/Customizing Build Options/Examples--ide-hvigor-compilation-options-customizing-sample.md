---
title: "Examples"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-sample
fileName: ide-hvigor-compilation-options-customizing-sample
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Customizing Your Build > Customizing Build Options"
updated: "2026-12-03 06:51:21"
---
# Examples

Before officially releasing an app, you need to thoroughly debug its code. The build behaviors of the debugging version and official release may be different. You can use **buildMode** to customize build differences between the two versions.

Assuming that the build product is **default**, the build behavior varies by build mode: obfuscation is enabled in **release** mode, and debugging is enabled in **debug** mode.

The example project contains the entry module that is delivered to the default build product. The module customizes two build modes, **debug** and **release**, and binds them to the default build product. The following figure shows a project example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/nNPuQt0RRZqJCLY-f6l8zg/en-us_image_0000002793022496.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D230BD5F9A16986706FAD611121B46834092E3414625A506581466EA8244DDE)

#### Example of Project-Level build-profile.json5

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
          "strictMode": {
            "caseSensitiveCheck": true,
            "useNormalizedOHMUrl": true
          }
        }
      }
    ],
    "buildModeSet": [
      {
        "name": "debug"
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

#### Example of Module-Level build-profile.json5

#### Entry Module

```
{
  "apiType": "stageMode",
  "buildOption": {
  },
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
      }
    },
    {
      "name": "debug",
      "debuggable": true,
      "arkOptions": {
        "obfuscation": {
          "ruleOptions": {
            "enable": false
          }
        }
      }
    }
  ],
  "buildModeBinder": [
    {
      "buildModeName": "release",
      "mappings": [
        {
          "buildOptionName": "release",
          "targetName": "default"
        }
      ]
    },
    {
      "buildModeName": "debug",
      "mappings": [
        {
          "buildOptionName": "debug",
          "targetName": "default"
        }
      ]
    }
  ],
  "targets": [
    {
      "name": "default",
    },
    {
      "name": "ohosTest",
    }
  ]
}
```

#### Specifying a Build Mode

#### Command Line Tool

Example 1: When building an app, if the build product is **default** and the build mode is **debug**, run the following command:

```
hvigorw --mode project -p product=default -p buildMode=debug assembleApp
```

The figure below shows an example of the build product.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/bqe7U5BdTAyuomXfOSb-Cg/en-us_image_0000002792862530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E7C19318703E36AF4548BC25A4607E4A7CEBDC002CEC4500324618EFFB528A3)

Example 2: When building an app, if the build product is **default** and the build mode is **release**, run the following command:

```
hvigorw --mode project -p product=default -p buildMode=release assembleApp
```

The figure below shows an example of the build product.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/7MmxGQA7SdyZ5FO-zxnpJA/en-us_image_0000002821742441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFF019C1E21543E8EA672A014C99F088487194BCC1C0C175780474F7366E4D69)

#### DevEco Studio GUI

On the DevEco Studio GUI, set **Product** to **default** and **Build Mode** to **debug**, and choose **Build** > **Build HAP(s)/APP(s)** > **Build APP(s)**. An app package with the build product being **default** and build mode being **debug** will be generated.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/l310i1j2THSeQwUrkjp_vA/en-us_image_0000002821742443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=D76D7CBE0860B964C37E05E8DEDD64674C95EF95D4F19F9CB13668F063092CBB)
