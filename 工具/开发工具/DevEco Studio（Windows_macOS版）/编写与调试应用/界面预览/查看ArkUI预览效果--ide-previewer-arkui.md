---
title: "查看ArkUI预览效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-previewer-arkui
fileName: ide-previewer-arkui
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 界面预览"
updated: "2026-11-28 01:33:17"
---
# 查看ArkUI预览效果

ArkUI预览支持页面预览、组件预览、多断点预览和卡片预览，下图中左侧图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/QVIgyRkpRuajI0m4_qhgZQ/zh-cn_image_0000002792863648.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E1C70048CD6B2073645F5DD5B5BCEE296DA2A5C0C4206E467F179A50CC20E96)为页面预览，中间图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/0HbZn2jiTbeFn7egrdTbVA/zh-cn_image_0000002793023608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A294FFD5D82058F7D88D90403857D40B2B5FDBA8FC5626F1A2EE5818CA03287)为组件预览，右侧图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/hY-s4sX_RvmGC8Np4p7R3A/zh-cn_image_0000002821823553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5056E1D43698F64F2AA5EFAA136FCA43F3CCB7E9BD82C619875971108E84DB3)为多断点预览，卡片预览在创建卡片文件后可直接预览。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/YxnwUj9bQQSHBfTRs93lBA/zh-cn_image_0000002821743551.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D15C5150FA5F465E8CEDDE2FA4E33E16DE97B9EFB6934C463A8827064846636)

#### 页面预览

ArkTS应用/元服务支持页面预览。页面预览通过在工程的ets文件头部添加@Entry实现。

@Entry的使用参考如下示例：

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### 组件预览

ArkTS应用/元服务支持组件预览。组件预览支持实时预览，不支持动态图和动态预览。组件预览通过在组件前添加注解@Preview实现，在单个源文件中，最多可以使用10个@Preview装饰自定义组件。

@Preview的使用参考如下示例：

```
@Preview({
  title: 'ContentTable'
})
@Component
struct ContentTablePreview {
  build() {
    Flex() {
      ContentTable({ foodItem: getDefaultFoodData() })
    }
  }
}
```

以上示例的组件预览效果如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/6MgIFJnVSOm-6_0UJ2Rlag/zh-cn_image_0000002821823559.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=559CFED3B0A3BF20E640A4578AF0DF61023A5027355DB3599080C001C4F67833)

组件预览默认的预览设备为Phone，若您想查看不同的设备，或者不同的屏幕形状，或者不同设备语言等情况下的组件预览效果，可以通过设置@Preview的参数，指定预览设备的相关属性。若不设置@Preview的参数，默认的设备属性如下所示：

```
@Preview({
  title: 'Component1',  //预览组件的名称
  deviceType: 'phone',  //指定当前组件预览渲染的设备类型，默认为Phone
  width: 1080,  //预览设备的宽度，单位：px
  height: 2340,  //预览设备的长度，单位：px
  colorMode: 'light',  //显示的亮暗模式，当前支持取值为light
  dpi: 480,  //预览设备的屏幕DPI值
  locale: 'zh_CN',  //预览设备的语言，如zh_CN、en_US等
  orientation: 'portrait',  //预览设备的横竖屏状态，取值为portrait或landscape
  roundScreen: false  //设备的屏幕形状是否为圆形
})
```

请注意，如果被预览的组件是依赖参数注入的组件，建议的预览方式是：定义一个组件片段，在该片段中声明将要预览的组件，以及该组件依赖的入参，并在组件片段上标注@Preview注解，以表明将预览该片段中的内容。例如，要预览如下组件：

```
@Component
struct Title {
  @Prop context: string; 
  build() {
    Text(this.context)
  }
}
```

建议按如下方式预览：

```
@Preview
@Component    //定义组件片段TitlePreview
struct TitlePreview {
  build() {
    Title({ context: 'MyTitle' })    //在该片段中声明将要预览的组件Title，以及该组件依赖的入参 {context: 'MyTitle'}
  }
}
```

#### 多断点预览

从26.0.0版本开始，ArkTS应用/元服务支持多断点预览，可以同时展示8个典型档位[断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301)的预览画面。在多断点预览模式下，不支持实时预览和极速预览；如果图片太大或图片太多，预览时可能无法显示。

多断点预览通过在工程的ets文件头部添加@Entry实现，示例如下：

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

以上示例的多断点预览效果如下图所示，会展示8个典型档位断点下的预览效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/tAOaulSKSkWjA4XiS7JxgA/zh-cn_image_0000002821743545.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=B38A5DD6DBC54B61A50B32520FB4E8AA8D62F680AF3BB91B2E77134E947209B7)

每个断点预览画面上均可点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/rgU_qgpPQWaIS734_6dHJg/zh-cn_image_0000002792863636.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8A1B79E08B9C6084E4B69AD809C5D8722C2565100924187DF5941D3EA490161)查看该断点档位下的组件树。

支持代码编辑器、UI界面和组件树三者之间的联动：

- 选中预览器UI界面中的组件，则组件树上对应的组件将被选中，同时代码编辑器中的布局文件中对应的代码块高亮显示。
- 选中布局文件中的代码块，则在UI界面会高亮显示，组件树上的组件节点也会呈现被选中的状态。
- 选中组件树中的组件，则对应的代码块和UI界面也会高亮显示。
- 不支持修改属性面板上的组件属性。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/dbVxZx73QSWTmM59-ucUfQ/zh-cn_image_0000002821823549.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=05E352B98B34F278438AEB4482D2FFCACBC9CF7371963987E2258E3A3575D161)

#### 卡片预览

创建卡片并选中卡片文件后，点击右侧边栏**Previewer**按钮即可预览卡片。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/0BtiZh9kRomS_T8jVbT2dA/zh-cn_image_0000002792863640.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=94ACFB6CF796F4BB2C84D006BA84CCAF28C18D43B4B09A6C737AE06C39FDA1CD)
