---
title: "实践说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-sample
fileName: ide-hvigor-compilation-options-customizing-sample
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 构建应用 > 定制构建 > 灵活定制编译选项"
updated: "2026-11-28 01:33:43"
---
# 实践说明

应用正式对外发布版本前，需要对应用进行代码调试。调试和正式发布版本，两者编译行为可能不同。此时，可以利用buildMode能力，来定制两个版本的编译差异性。

假设其中构建产物均为default，但编译行为不同：release模式下使能混淆，debug模式下使能调试。

示例工程中包含一个模块entry，将entry模块交付到构建产物default中，模块定制两种不同的编译模式debug、release，将两种构建模式均绑定到构建产物default中。工程示例图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/2kM_nzSHTKCRwA4nHGXVvg/zh-cn_image_0000002793022496.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=95724E66AA897AF1450884A7AEA62243250380E11C33004DCF409CB7AC63E888)

#### 工程级build-profile.json5示例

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

#### 模块级build-profile.json5示例

#### entry模块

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

#### 指定构建模式

#### 命令行

示例1：构建APP时，构建产物为default，指定构建模式为debug，可执行如下命令：

```
hvigorw --mode project -p product=default -p buildMode=debug assembleApp
```

编译产物示例如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/9hEoSJ-8QEOWTnxPZi69IQ/zh-cn_image_0000002792862530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=059E75284F0B70D2DAB106BA6AF521570E9AE9FE56E3B89440E67C7CD9D20C48)

示例2：构建APP时，构建产物为default，指定构建模式为release，可执行如下命令：

```
hvigorw --mode project -p product=default -p buildMode=release assembleApp
```

编译产物示例如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/8LmM91q9QuuC__gBfGmWjg/zh-cn_image_0000002821742441.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEED21920BE7FFAF7E07E2B52366E2E7A36D02D3A88CD42C086112D70BB1F209)

#### DevEco Studio界面

在DevEco Studio界面进行可视化配置，Product选择default，Build Mode选择debug后，点击Build -> Build Hap(s)/APP(s) -> Build APP(s) ，打包出产物为default、构建模式为debug的APP包。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/zuOQxQFkRUyxZCxeCsZ2MQ/zh-cn_image_0000002821742443.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E2FDD26F354C45F2DFF2010BB7ACFEBC24AD76C82E3B9E4E5AAB356A442AF46)
