---
title: "Image加载失败时显示不同图片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1424
fileName: faqs-arkui-1424
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:13"
---
# Image加载失败时显示不同图片

#### 问题现象

如何在Image组件加载失败时，将加载中的图片替换为失败状态的图片？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/4oVxUPSdTZyxJomUE-7pRA/zh-cn_image_0000002628603744.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=A00A154D139D022EE84758EB18CB9FE677E91ECB687E37C67E1C9D4963074348)

#### 背景知识

[Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image)是图片组件，通过图片数据源获取图片，用于后续渲染展示。当加载图片失败或图片尺寸为0时，图片组件大小自动为0，不跟随父组件的布局约束；加载成功且组件不设置宽高时，其显示大小自适应父组件。

#### 解决方案

引入状态变量控制图片的加载状态，当加载失败时切换状态为“error”，具体步骤如下：

1. 引入状态变量status，并设置初始值“loading”。
2. 通过alt设置图片加载时显示的占位图，并通过状态变量status控制图片变化。
3. 在回调函数onError中设置状态变量status为“error”，实现图片切换功能。

完整示例参考如下：

```
@Entry
@Component
struct ImageComponentExample {
  @State status: string = 'loading';
  @State loadingImg: Resource = $r('sys.media.clone_app_badge_1');
  @State errorImg: Resource = $r('sys.media.clone_app_badge_2');

  build() {
    Column() {
      Image('')
        .width(300)
        .height(300)
        .margin(15)
        .alt(this.status === 'loading' ? this.loadingImg : this.errorImg)
        .onError(() => {
          // 通过定时器延迟3s，方便观察加载中和加载失败过程图片的切换
          setTimeout(() => {
            this.status = 'error';
          }, 3000);
        });
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center);
  }
}
```
