---
title: "Text组件如何分布在Stack组件的四个角"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-816
fileName: faqs-arkui-816
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:09"
---
# Text组件如何分布在Stack组件的四个角

#### 问题现象

Stack组件中有四个Text组件，如何使子组件分别分布在Stack组件的左上角，右上角，左下角，右下角？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/uXS2Thz9R7e3sYmQ1F5p_w/zh-cn_image_0000002628557804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=647014D85B5DD10B8DB905D817449D2AF2421EF5FB15F9C7CE3BD6DDF6C4F507)

#### 背景知识

[justifyContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column#justifycontent8)：设置子组件在水平或垂直方向上的对齐格式。

#### 解决方案

首先将左上角、右上角的两个Text组件外层嵌套一个Row组件，左下角、右下角的两个Text组件外层嵌套一个Row组件，再将两个Row组件外层嵌套一个Column组件，最后给Row组件和Column组件添加justifyContent属性即可实现。

```
@Entry
@Component
struct StackDemo {
  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Column() {
        Row() {
          Text('左上角')
          Text('右上角')
        }.width('100%')
        .justifyContent(FlexAlign.SpaceBetween) // 设置子组件在水平方向上的对齐格式。

        Row() {
          Text('左下角')
          Text('右下角')
        }
        .width('100%')
        .justifyContent(FlexAlign.SpaceBetween) // 设置子组件在水平方向上的对齐格式。
      }
      .justifyContent(FlexAlign.SpaceBetween) // 设置子组件在垂直方向上的对齐格式。
      .width('100%')
      .height('100%')
    }
  }
}
```
