---
title: "如何加载和使用自定义字体"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-21
fileName: faqs-arkui-21
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# 如何加载和使用自定义字体

1. 字体管理中@ohos.font (注册自定义字体)。
  从DevEco Studio 6.0.0 Beta2版本开始，新建工程或模块时，默认创建的模块不会对非resources目录下的资源进行打包，需使能相关开关：模块的build-profile.json5中buildOption > resOptions > copyCodeResource > enable设置为true，详见resOptions中[copyCodeResource](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile#table1476161719356)相关介绍。
2. 设置对应文本的字体家族。可参考以下代码：
  ```
  // xxx.ets
  import { Font } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct FontExample {
    @State message: string = 'Hello World';
  
    aboutToAppear() {
      // Register in black font
      let font: Font = this.getUIContext().getFont()
      font.registerFont({
        familyName: 'Condensed_Black', // Registered font name
        familySrc: '/font/Sans_Condensed_Black.ttf' // The font folder is at the same level as the pages directory
      })
  
      // Register in black oblique font
      font.registerFont({
        familyName: 'Condensed_Black_Italic', // Registered font name
        familySrc: '/font/Sans_Condensed_Black_Italic.ttf' // The font folder is at the same level as the pages directory
      })
    }
  
    build() {
      Column() {
        Text(this.message)
          .align(Alignment.Center)
          .fontSize(50)
          .fontFamily('Condensed_Black') // Use black font
        Text(this.message)
          .align(Alignment.Center)
          .fontSize(50)
          .fontFamily('Condensed_Black_Italic') // Use black oblique font
        Text(this.message)
          .align(Alignment.Center)
          .fontSize(50)
      }
      .width('100%')
      .margin({ top: 30 })
    }
  }
  ```

效果如图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/qFK1Ho_PRpKmXSoR76FNIQ/zh-cn_image_0000002654835219.png?HW-CC-KV=V1&HW-CC-Date=20261205T121431Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBDE91F99363DC29B3EBE312A536978D9B3907E3A2BDDEAC5A5E7BF95EFAFDCD)
