---
title: "如何实现宿主组件隐藏而绑定的半模态页面仍显示的效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-759
fileName: faqs-arkui-759
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:14"
---
# 如何实现宿主组件隐藏而绑定的半模态页面仍显示的效果

#### 问题现象

在开发HarmonyOS应用时，为宿主组件绑定了半模态页面，点击后显示半模态页面。而该组件可以隐藏，如何在组件隐藏时，绑定的半模态页面仍显示的效果？目前宿主组件和半模态页面会同时消失。

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/b5ixSiV0TnqnVA7QxDxF8w/zh-cn_image_0000002628395792.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AE2A166B59BB5E19AFC60E6A53EBF526F72041084789517325323DABCA43548)

问题代码示例参考如下：

```
@Entry
@Component
struct Index {
  @State isShow: boolean = true;
  @State sheetShow: boolean = false;

  @Builder
  SheetBuilder() {
    Text('半模态内容')
      .margin({ top: 16 })
  }

  build() {
    Column({ space: 16 }) {
      Text('点击')
        .fontSize(24)
        .fontWeight(FontWeight.Bold)
        .onClick(() => {
          this.sheetShow = !this.sheetShow;
          setTimeout(() => {
            // 隐藏绑定bindSheet的组件
            this.isShow = false;
          }, 3000)
        })

      if (this.isShow) {
        Text('绑定bindSheet的组件')
          .bindSheet($$this.sheetShow, this.SheetBuilder(), {
            height: 500
          })
      }
    }
    .padding(24)
    .height('100%')
    .width('100%')
  }
}
```

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/Q59PRAubQ42YHO5Dl-K4KQ/zh-cn_image_0000002658795059.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2A7444BB341D97133AAB6DB98368A0BD16A55DC4AACEA8BE0A9496A30C6E6B0)

#### 背景知识

- 半模态转场默认是模态形式的非全屏弹窗式交互页面，允许部分底层父视图可见，帮助用户在与半模态交互时保留其父视图环境。
- visibility是ArkUI框架中用于控制组件显隐状态的通用属性，通过设置不同Visibility枚举值可实现三种显示模式：完全可见（Visibility.Visible）、不可见但占位（Visibility.Hidden）、完全隐藏不占位（Visibility.None），该属性是组件的通用属性，是处理动态界面布局的核心工具之一。

#### 解决方案

问题代码中通过isShow控制了整个宿主组件的存在与否。当宿主组件不存在时，与其绑定的半模态弹窗自然也不存在。

可以通过控制Visibility.Visible与Visibility.None模式的切换，控制宿主组件的显隐，当宿主组件隐藏时，仍然存在于组件树中，半模态页面也会显示。

```
@Entry
@Component
struct SemiModal {
  @State isShow: boolean = true;
  @State sheetShow: boolean = false;

  @Builder
  SheetBuilder() {
    Text('半模态内容')
      .margin({ top: 16 })
  }

  build() {
    Column({ space: 16 }) {
      Text('点击')
        .fontSize(24)
        .fontWeight(FontWeight.Bold)
        .onClick(() => {
          this.sheetShow = !this.sheetShow;
          setTimeout(() => {
            // 隐藏绑定bindSheet的组件
            this.isShow = false;
          }, 3000);
        })

      Text('绑定bindSheet的组件')
        // 利用visibility属性控制组件的显隐
        .visibility(this.isShow ? Visibility.Visible : Visibility.None)
        .bindSheet($$this.sheetShow, this.SheetBuilder(), {
          height: 500
        })
    }
    .padding(24)
    .height('100%')
    .width('100%')
  }
}
```
