---
title: "Badge组件如何实现点击灰点处和按钮事件都生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1577
fileName: faqs-arkui-1577
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:26"
---
# Badge组件如何实现点击灰点处和按钮事件都生效

#### 问题现象

点击按钮蓝色部分才会响应点击事件，被灰点遮挡的部分点击无响应，如何实现点击灰点处和按钮事件都生效？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/twEjq4VIT7yKglSaTuICSg/zh-cn_image_0000002658969083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=E474614FAFB93A3C472C18437D2677EA12CE362AC9F5CFE4E8DD67EAAE39666E)

问题代码示例参考如下：

```
@Entry
@Component
struct BadgeClickTest {
  @State badgeCount: number = 80;

  build() {
    Stack() {
      Badge({
        count: this.badgeCount,
        maxCount: 99,
        position: { x: 90, y: 5 },
        style: {
          fontSize: '20vp',
          badgeColor: '#ddd',
          badgeSize: 30,
          borderWidth: 0
        }
      }) {
        Button('点击+1')
          .width(170)
          .padding({ left: 25 })
          .fontSize(18)
          .align(Alignment.Start)
          .onClick(() => {
            this.badgeCount += 1
          })
          .backgroundColor('#0D5AF5')
      }
    }.width('100%').height('100%')
  }
}
```

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/WeGnw8SbR1y-eFYdmBafcQ/zh-cn_image_0000002658849135.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=D677731A3FBE40B0BF5A4DE12C62C1DF15815AF069FA6BB5EE380FB500A5D7FA)

#### 背景知识

- Badge：信息标记组件，可以附加在单个组件上用于信息提醒的容器组件。
- Stack：堆叠容器，子组件按照顺序依次入栈，后一个子组件覆盖前一个子组件。

#### 解决方案

将按钮点击事件迁移至Badge组件，可以实现点击灰点处和按钮事件都生效。

```
@Entry
@Component
struct BadgeClickTest {
  @State badgeCount: number = 80;

  build() {
    Stack() {
      Badge({
        count: this.badgeCount,
        maxCount: 99,
        position: { x: 90, y: 5 },
        style: {
          fontSize: '20vp',
          badgeColor: '#ddd',
          badgeSize: 30,
          borderWidth: 0
        }
      }) {
        Button('点击+1')
          .width(170)
          .padding({ left: 25 })
          .fontSize(18)
          .align(Alignment.Start)
      }
      .onClick(() => {
        // 将按钮点击事件迁移至Badge组件
        this.badgeCount += 1;
      })
    }
    .width('100%')
    .height('100%')
  }
}
```
