---
title: "应用加载自定义Symbol"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-custom-symbol-res-register
fileName: ui-design-custom-symbol-res-register
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > UI Design Kit（UI设计套件）"
updated: "2026-11-30 07:09:37"
---
# 应用加载自定义Symbol

#### 场景介绍

从5.1.1 (19)版本开始，新增支持资源注册。

适用于需要快速定制应用内[Symbol图标](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-symbolregister)，不想强依赖于系统版本中预制的系统Symbol图标资源。

#### 约束条件

资源注册支持Phone、Tablet、PC/2in1设备。

#### 开发步骤

1. 将Symbol图标资源（TTF文件，设计规范参见[图标设计文档](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-icons-0000001929854962#section26702397263)）与动效参数资源（JSON文件）放入entry/src/main/resources/rawfile目录下，可在此目录下新建子目录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/BU-RHXSdTeWD7RxUzAs_9g/zh-cn_image_0000002826511967.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=6237A5D9E5C3251CFC6B9DE3CE2DBB48305125FC518F74A1F3F01A95403826DA)
2. 多语言场景，在entry/src/main/resources目录中对应语言目录下的string.json文件中配置对应的Symbol图标Unicode值。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/ekJ9s7TuRZmlZN0qN3aD0g/zh-cn_image_0000002798151968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=38939054C7EB4707BAD5C676D73967F7E51D406237BE15677424F539448314FD)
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
3. 导入相关模块。
  ```
  import { symbolRegister } from '@kit.UIDesignKit'
  import { BusinessError } from '@kit.BasicServicesKit'
  ```
4. 在通过SymbolGlyph/SymbolSpan组件展示自定义Symbol图标前，需要注册加载图标资源与动效参数资源。在需要展示自定义Symbol图标的页面通过SymbolGlyph/SymbolSpan组件展示该图标。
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/yMTTYcS5QPqxME-7fB5YSA/zh-cn_image_0000002797992040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A37BD4263FED257B4668390EE33E27B13D123339D82B8E2EB94F6E9DB98284C)
