---
title: "Examples"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-sample
fileName: ide-hvigor-get-build-profile-para-sample
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Customizing Your Build > Obtaining Customized Build Parameters"
updated: "2026-12-03 06:51:21"
---
# Examples

This section describes the configuration of project-level and module-level customized parameters and the switch of products to display different messages.

#### Creating a Project and a HAR Module

To use a custom parameter **productMessage** across all modules in your project, you can configure the project-level **build-profile.json5** file as follows.

You can switch between different **productMessage** values by changing the product.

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
            // Project-level custom parameter 
            "buildProfileFields": {
              "productMessage": 'defaultMessage'
            }
          }
        }
      },
      {
        "name": "mirror",
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1",
        "runtimeOS": "HarmonyOS",
        "buildOption": {
          "arkOptions": {
            // Project-level custom parameter 
            "buildProfileFields": {
              "productMessage": 'mirrorMessage'
            }
          }
        }
      },
      {
        "name": "product",
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1",
        "runtimeOS": "HarmonyOS",
        "buildOption": {
          "arkOptions": {
            // Project-level custom parameter 
            "buildProfileFields": {
              "productMessage": 'productMessage'
            }
          }
        }
      }
    ],
    "buildModeSet": [
      {
        "name": "debug",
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
            // Associate with multiple products.
            "default",
            "product",
            "mirror"
          ]
        }
      ]
    },
    {
      "name": "har",
      "srcPath": "./har"
    }
  ]
}
```

Configure the following code in

build-profile.json5

of the HAR module:

```
{
  "apiType": "stageMode",
  "buildOption": {
    "arkOptions": {
      // Customized parameter of the HAR module
      "buildProfileFields": {
        "targetMessage1": 'this is target buildProfileValue1',
        "targetMessage2": 'this is target buildProfileValue2'
      }
    }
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
          },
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

Add the following code to **MainPage.ets** of the HAR module:

```
import BuildProfile from "../../../../BuildProfile"

@Preview
@Component
export struct MainPage {
  // The default value is the value of productMessage configured in the project-level BuildProfile.
  @State message: string = BuildProfile.productMessage
  build() {
    Row() {
      Column() {
        Flex({ direction: FlexDirection.Row, alignItems: ItemAlign.Start, justifyContent: FlexAlign.SpaceAround }) {
          Button("Button 1").width("40%")
            .onClick(() => {
              // Click to display the customized field targetMessage1.
              this.message = BuildProfile.targetMessage1;
            })
          Button("Button 2").width("40%")
            .onClick(() => {
              // Click to display the customized field targetMessage2.
              this.message = BuildProfile.targetMessage2;
            })
        }.margin(20)
        .width(315)
        Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Start, justifyContent: FlexAlign.SpaceBetween }) {
          Text(this.message)
            .textAlign(TextAlign.Start)
            .fontSize(12)
            .border({ width: 1 })
            .padding(10)
            .width('100%')
        }.height(600).width(350).padding({ left: 35, right: 35})
      }
    }
  }
}
```

Reference the local HAR module in **oh-package.json5** of the HAP:

```
{
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    "har": "file:../har"
  }
}
```

Reference the HAR package in the **Index.ets** file of the HAP and use the **MainPage** method:

```
import { MainPage } from "har"

@Entry
@Component
struct Index {
  build() {
    Row() {
      MainPage()
    }
  }
}
```

#### Pushing the Package to the Device for Debugging After Preview or Signing

Select the target HAR module and click **Generate Build Profile 'har'**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/q4mk2eb6QzK0X6_wp4qmvQ/en-us_image_0000002792863622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A0D6779723544860250FA1111BE6309ADC98DA616923732C369F529EF5D3846)

If **Product** is set to **default**, the initialized message is **defaultMessage**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/6v2IJQ11STKNWYPUOIdHkA/en-us_image_0000002821743531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=95A78CAB7B5A1A008ED2D317D6DB842EB4A7BF413D74DE488FE8F23869B52126)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/s3JDAThXSwul9qYI45jcYw/en-us_image_0000002821743529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=39CD0240F8C8EA60AC8A2AFE3E1A4E56703D4D2B22FC372C25D514B64B7D4829)

By switching **Product** values, you can use different custom parameters to initialize the message.

Switch **Product** to **mirror**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/BO8ZaFIpQ1Wgh-IGhOGHyg/en-us_image_0000002821823527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=87C77566B642153CDF78B457FAFEC0E9F7761A2206BDF07D97BEF5AB0A7F531D)

The initialized message is **mirrorMessage**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/drQh79DvTbWS2uVJWjbLPw/en-us_image_0000002821823539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=63072984F716D52D9E867CD72A86B42CE239F61E8D51251F969AAB73AF4858A2)

You can click a button to change the message to the corresponding customized value.

**Figure 1**Clicking Button1 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/OAlOlTt6SUq_laDGauYe0g/en-us_image_0000002793023594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BB6560BA4B8E5B210322AF5A650C4F6711B4B73200B42A083452F8023153656)

**Figure 2**Clicking Button2 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/FB2TTV8QR-WPPMssieolQw/en-us_image_0000002792863618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B20818386621E433595794EF83080EFA3C60019A20E5334692AA2A9D127022F)
