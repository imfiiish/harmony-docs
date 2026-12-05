---
title: "如何让一个组件显示在另一个组件上面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1443
fileName: faqs-arkui-1443
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:13"
---
# 如何让一个组件显示在另一个组件上面

#### 问题现象

两个独立的A、B组件，需要A组件在B组件的上面显示。在不使用Stack的情况下，有什么方案能够实现？

#### 背景知识

- position：绝对定位，确定子组件相对父组件内容区的位置。当父容器为Row/Column/Flex时，设置position的子组件不占位。
- zIndex：设置组件的堆叠顺序，zIndex值越大，显示层级越高，即zIndex值大的组件会覆盖在zIndex值小的组件上方。

#### 解决方案

使用position定位属性，将A组件脱离标准流，配合zIndex设置A组件的层级将其展示在上层，实现A组件展示在B组件上层的效果。

示例代码如下：

```
@Entry
@Component
struct ZIndexExample {
  build() {
    Column() {
      Button('A组件')
        .width(200)
        .height(50)
        .fontColor(Color.Black)
        .backgroundColor('#d9dadd')
        .position({ x: 90, y: 50 })
        .zIndex(99)
      Column() {
        Text('B组件').padding({top:20});
      }
      .width('90%').height(150).backgroundColor('#f2f3f5').borderRadius(10)
    }
    .width('100%')
  }
}
```

运行效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/7wH12xu5QtGb23jcexokYQ/zh-cn_image_0000002628764156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AEF1184A7F5F9FE3C43A40E691D18BA1955C51B975B8FDB7FC3FFB364EF7197)

#### 常见FAQ

Q：默认情况下，不指定组件的zIndex值，默认是多少？

A：默认情况下，组件的zIndex值是0。
