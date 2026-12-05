---
title: "在折叠屏展开态下，页面内容重叠"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-803
fileName: faqs-arkui-803
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:33"
---
# 在折叠屏展开态下，页面内容重叠

#### 问题现象

在折叠屏展开态下，页面部分内容出现了重叠。效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/03SVLvhkQpGZTCRkS-YvwQ/zh-cn_image_0000002658917107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=476F37C50FD0DD927421C59D249E79A1AA195AD8988ED7061B0F82CACE76D1E1)

#### 背景知识

[尺寸设置](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size)：可设置组件的宽高、边距。通过设置width、height、padding、margin等尺寸通用属性调整组件尺寸。

#### 问题定位

使用[DevEco Testing](https://developer.huawei.com/consumer/cn/download/deveco-testing)查看页面布局，发现子组件的高度大于父组件的高度，溢出了父组件的范围。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/tZwb1anFROGL0uUwzSX6Yw/zh-cn_image_0000002628397886.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7C03408AF80C64FDF77C6808DA61D1ABC424CCD3B81E985EDE9C87C5FACA825)

#### 分析结论

当前页面子组件的高度大于父组件的高度，溢出了父组件的范围，导致在折叠屏展开态下，页面内容重叠。

#### 修改建议

父组件不设置高度或将高度设置为auto，使父容器的高度自适应子组件的高度。示例代码如下：

```
@Entry
@Component
struct HeightAutoPage {
  message: string = 'Hello World';
  controller: VideoController = new VideoController();

  build() {
    Column() {
      Scroll() {
        Column() {
          Column() {
            Image($r('app.media.startIcon')) // 请替换成实际资源图片
              .width('20%')
              .objectFit(ImageFit.Contain);
            Text(this.message)
              .fontSize(20)
              .fontWeight(600)
              .margin({ top: 16, bottom: 16 });
            Image($r('app.media.startIcon')) // 请替换成实际资源图片
              .width('20%')
              .objectFit(ImageFit.Contain);
            Text(this.message)
              .fontSize(20)
              .fontWeight(600)
              .margin({ top: 16, bottom: 16 });
            Image($r('app.media.startIcon')) // 请替换成实际资源图片
              .width('20%')
              .objectFit(ImageFit.Contain);
            Text(this.message)
              .fontSize(20)
              .fontWeight(600)
              .margin({ top: 16, bottom: 16 });
            Image($r('app.media.startIcon')) // 请替换成实际资源图片
              .width('20%')
              .objectFit(ImageFit.Contain);
          }
          .width('100%')
          .height('auto') // 父组件高度设置为auto，使父容器的高度自适应子组件的高度
          .margin({ top: 16 });

          Text(this.message)
            .fontSize(20)
            .fontWeight(600)
            .margin({ top: 16, bottom: 16 });
          Column()
            .width('100%')
            .height(300)
            .backgroundColor('#f1f3f5');
        }
        .justifyContent(FlexAlign.Start);
      }
      .height('100%')
      .width('100%')
      .scrollBar(BarState.Off);
    }
    .height('100%')
    .width('100%');
  }
}
```

效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/B0PwJm4IRRuHOSkCOrWAZA/zh-cn_image_0000002658797155.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAD205ED74D3056F7CE2B1EF6DB7F6CC4D3E292161ACC12736691FC6D2E5BE5D)
