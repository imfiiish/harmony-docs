---
title: "Loading a Custom Symbol for an App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-custom-symbol-res-register
fileName: ui-design-custom-symbol-res-register
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit"
updated: "2026-12-02 11:49:46"
---
# Loading a Custom Symbol for an App

#### Use Case

The function of registering resources is available since version 5.1.1(19).

Resources can be registered to facilitate rapid, app-specific [symbol icon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-symbolregister) customization, without relying on symbol icon resources preset in the system.

#### Constraints

The resource registration function supports phones, tablets, and PCs/2-in-1 devices.

#### Development Procedure

1. Place the symbol icon resources (TTF files) and animation parameter resources (JSON file) under the **entry/src/main/resources/rawfile** directory where you can create a subdirectory. For details about the icon design specifications, see [Icon Design](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-icons-0000001929854962#section26702397263).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/FTRcQSavSJu4UDtYysjG8g/en-us_image_0000002828669587.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=B001B8D894FD881EE9364B9610E045E5BA45509D1DB8DCFF392132B5AE07766D)
2. To support multilingual scenarios, configure the Unicode value for a symbol icon in the **string.json** file within the specific language subdirectory under the **entry/src/main/resources** directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/w8kx4we3QtyaNr8_kHO00g/en-us_image_0000002800269704.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DD8B6B4571E741A7256C30CF77B198C73BAD5E5428DC7754D8504C8BD00E8C4)
  ```
  {
    "string": [
      {
        "name": "symbol_custom_phone_fill_1",
        "value": "0x100016"
      }
    ]
  }
  ```
3. Import required modules.
  ```
  import { symbolRegister } from '@kit.UIDesignKit'
  import { BusinessError } from '@kit.BasicServicesKit'
  ```
4. Register and load the symbol icon and animation parameter resources before displaying the custom symbol icon using **SymbolGlyph/SymbolSpan**. Display the symbol icon on the target page using the **SymbolGlyph/SymbolSpan** component.
  ```
  @Entry
  @Component
  struct Index {
    aboutToAppear(): void {
      try {
        let result = symbolRegister.registerSymbol($rawfile("symbol/symbol_register.ttf"), $rawfile("symbol/symbol_register.json"));
      } catch (error) {
        let err = error as BusinessError;
        console.error("errCode: " + err.code)
        console.error("error: " + err.message);
      }
    }
    build() {
      Column(){
        SymbolGlyph($r('app.string.symbol_custom_phone_fill_1'))
      }
      .width('100%')
      .height('100%')
    }
  }
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/m2NyQoDpRwuTf1u3U7oasg/en-us_image_0000002800109768.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0C41AAD58C04DAF5A52D8F90B375ABF197A149408781D93146995B29DD8CD88)
