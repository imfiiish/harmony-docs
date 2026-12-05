---
title: "朗读多语言内容"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-multilingual
fileName: scenario-multilingual
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Accessibility Kit（无障碍服务） > 提升应用的无障碍体验 > 提升屏幕朗读无障碍体验"
updated: "2026-11-30 07:11:37"
---
# 朗读多语言内容

#### 设计场景

当对朗读内容进行标注时，须对标注字符串进行多语种翻译，具体支持的语种和应用本身界面支持的语种保持一致。若采用多个字符串进行朗读内容的拼接，需考虑多语种的情况，避免拼接后朗读错误，例如阿拉伯语从右到左。

#### 开发流程

```
@Entry
@Component
export struct Rule_2_1_10 {
  title: string = 'Rule 2.1.10';
  private multilingual: string = 'It is convenient: 屏幕朗读已开启 and use';

  build() {
    NavDestination() {
      Column() {
        Flex({
          direction: FlexDirection.Column,
          alignItems: ItemAlign.Center,
          justifyContent: FlexAlign.Center,
        }) {
          Row() {
            Text(this.multilingual)
              .fontSize(30)
              .fontColor(Color.Blue)
          }
          .width('80%')
        }
        .width('100%')
        .height('100%')
        .backgroundColor(Color.White)
      }
    }.title(this.title)
  }
}
```
