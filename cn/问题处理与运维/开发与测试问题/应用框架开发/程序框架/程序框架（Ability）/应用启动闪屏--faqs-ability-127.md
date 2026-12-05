---
title: "应用启动闪屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-127
fileName: faqs-ability-127
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:37"
---
# 应用启动闪屏

#### 问题现象

应用在冷启动时出现闪屏现象。

#### 背景知识

- syncLoad：设置是否同步加载图片。
  | 参数名 | 类型 | 必填 | 说明 |
  | --- | --- | --- | --- |
  | value | boolean | 是 | 是否同步加载图片，默认是异步加载。同步加载时阻塞UI线程，不会显示占位图。默认值：false，false表示异步加载图片，true表示同步加载图片。 |
- startWindow标签：该标签指向一个profile文件资源，用于指定UIAbility组件启动页面的配置文件。
- startWindowBackground：标识当前UIAbility组件简易启动页面背景颜色资源文件的索引，取值为长度不超过255字节的字符串。

#### 问题定位

- 排查应用resources/base/profile下，是否有start_window.json文件。
  - 有start_window.json文件：查看文件中startWindowBackgroundColor是否设置为透明背景。
  - 没有start_window.json文件：查看module.json5配置文件中startWindowBackground是否设置为透明背景。
- 查看应用闪屏页面是否使用Image组件并启用syncLoad来同步加载图片。

#### 分析结论

- 启动页背景色没有设置为透明色，导致应用启动闪屏。
- 闪屏页背景图片异步加载，导致应用启动闪屏。

#### 修改建议

- 在module.json5中设置透明背景。
  ```
  "startWindowIcon": "$media:splash_icon",
  "startWindowBackground": "$color:transparent",
  ```
- 使用syncLoad同步加载图片。
  ```
  @Entry
  @Component
  struct SplashPage {
    build() {
      Column() {
        Image($r('app.media.splash_bg'))
          .width('100%')
          .height('100%')
          .syncLoad(true) // 同步加载避免闪屏
      }
    }
  }
  ```
