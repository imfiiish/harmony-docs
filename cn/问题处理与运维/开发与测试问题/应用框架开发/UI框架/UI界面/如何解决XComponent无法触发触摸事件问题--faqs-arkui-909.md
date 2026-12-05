---
title: "如何解决XComponent无法触发触摸事件问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-909
fileName: faqs-arkui-909
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:01"
---
# 如何解决XComponent无法触发触摸事件问题

#### 问题现象

在XComponent组件中绑定onTouch方法，但发现该方法中的日志未被输出，表明onTouch事件未能正常触发。

问题参考如下：

```
Column() {
  XComponent({
    id: 'xcomponentId-00',
    type: "12314",
    libraryname: 'nativerender'
  })
    .onTouch((event: TouchEvent) => {
      console.info(`onTouch ${event.type}`)
    })
}
.height(CommonConstants.XCOMPONENT_HEIGHT)
.width('100%')
```

#### 背景知识

[XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-xcomponent)接口提供用于图形绘制和媒体数据写入的Surface，XComponent负责将其嵌入到视图中，支持应用自定义Surface位置和大小。当XComponentType参数为SURFACE或TEXTURE时，支持[onTouch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-touch#ontouch)等通用事件。

#### 解决方案

1. 当问题代码中使用XComponent(value: {id: string, type: XComponentType, libraryname?: string, controller?: XComponentController})接口时，若配置了libraryname参数，点击事件、触摸事件、按键事件等通用事件将仅响应C-API侧的事件接口，因此问题代码中的onTouch事件无法被触发。
2. 为使onTouch事件正常响应，建议改用不含libraryname参数的XComponent(options: XComponentOptions)接口进行配置。
  ```
  @Entry
  @Component
  struct TouchEventDemo {
    xComponentController: XComponentController = new XComponentController();
    private aiController: ImageAnalyzerController = new ImageAnalyzerController();
    private options: ImageAIOptions = {
      types: [ImageAnalyzerType.SUBJECT, ImageAnalyzerType.TEXT],
      aiController: this.aiController
    };
  
    build() {
      RelativeContainer() {
        Column() {
          XComponent({
            type: XComponentType.SURFACE,
            controller: this.xComponentController,
            imageAIOptions: this.options
          })
            .onTouch((event: TouchEvent) => {
              console.info(`onTouch ${event.type}`);
            })
        }
        .height('100%')
        .width('100%')
      }
    }
  }
  ```
