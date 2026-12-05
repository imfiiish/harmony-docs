---
title: "网络连接中断播报"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-operation-error
fileName: scenario-operation-error
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Accessibility Kit（无障碍服务） > 提升应用的无障碍体验 > 提升屏幕朗读无障碍体验"
updated: "2026-11-30 07:11:56"
---
# 网络连接中断播报

#### 设计场景

比如网络连接错误，或者其他警告信息，不能仅仅以颜色区分，需要实时告诉用户错误提示和改进方法。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/-59MCDr8Q1C6YXOMLy6bxg/zh-cn_image_0000002826510767.png?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=92CA57AE64D145A756D9216D6DD8570EB28B216254421F47E6C21A85DE0CBBE9)

#### 开发流程

如下是一个将连接中断播报出来的例子。

```
@Entry
@Component
export struct Rule_2_1_9 {
  title: string = 'Rule 2.1.9';

  build() {
    NavDestination() {
      Column() {
        Flex({
          direction: FlexDirection.Column,
          alignItems: ItemAlign.Center,
          justifyContent: FlexAlign.Center,
        }) {
          Row() {
            Text('Connection state').fontSize(30)
          }
          Row() {
            Radio({ value: 'Radio1', group: 'radioGroup' }).checked(true)
              .radioStyle({
                checkedBackgroundColor: Color.Red
              })
              .height(50)
              .width(50)
              .onChange((isChecked: boolean) => {
                console.info('Radio1 status is: ', isChecked);
              })
            Text('Connection interrupted').fontColor(Color.Red)
          }
          .width('80%')
          .accessibilityGroup(true) // 将单选和文本合并到单个对象中。
        }
        .width('100%')
        .height('100%')
        .backgroundColor(Color.White)
      }
    }.title(this.title)
  }
}
```
