---
title: "RichEditor获取ImageSpan中图片信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-943
fileName: faqs-arkui-943
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:33"
---
# RichEditor获取ImageSpan中图片信息

#### 问题现象

在RichEditor组件中通过$r('app.media.background')方式添加ImageSpan，并使用getSpans获取span信息时，由于base目录中的资源文件会被编译成二进制文件并分配资源ID，导致获取的图片名称与实际图片名称不一致。

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/mZByhwj7QhyHiK5iscEhGw/zh-cn_image_0000002658800487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD693904CF46FA400BA2D3FEA2F4E89D99FBDBE1A9CC88B1D737B7799D5DC6C3)

#### 背景知识

[RichEditor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-richeditor)是支持图文混排和文本交互式编辑的组件，可以通过[getSpans](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-richeditor#getspans)方法获取所有span信息。

#### 解决方案

将图片资源放到rawfile文件夹下，再通过getSpans获取valueResourceStr字段，能够正常获取到图片的名称。

```
@Entry
@Component
struct RichEditorPage {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };

  build() {
    Column() {
      RichEditor(this.options)
        .onReady(() => {
          this.controller.addTextSpan('点击按钮在此处添加image。', {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          });
        })
        .width('100%')
        .height(100);
      Row() {
        Button('添加图片', {
          buttonStyle: ButtonStyleMode.NORMAL
        })
          .height(30)
          .fontSize(13)
          .onClick(() => {
            this.controller.addImageSpan($rawfile('background.png'), {
              imageStyle: {
                size: ['57px', '57px']
              }
            });
          });
        Button('获取图片span', {
          buttonStyle: ButtonStyleMode.NORMAL
        })
          .onClick(() => {
            this.controller.getSpans({ start: 0 }).forEach(item => {
              console.info(`imageName is : ${(item as RichEditorImageSpanResult).valueResourceStr}`);
            });
          });
      }
      .justifyContent(FlexAlign.SpaceAround)
      .width('100%');
    }
    .border({ width: 1 });
  }
}
```

效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/AYysmiOHS7uJDC7MIGmosA/zh-cn_image_0000002628561128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D0CFA38EF97AEBCE7688B810B170BBE8B200B03741DAC61154B645BB52395B3)
