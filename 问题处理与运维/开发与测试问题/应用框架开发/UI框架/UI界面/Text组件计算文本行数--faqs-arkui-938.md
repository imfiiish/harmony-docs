---
title: "Text组件计算文本行数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-938
fileName: faqs-arkui-938
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:17"
---
# Text组件计算文本行数

#### 问题现象

当文本内容过长，或当文本内容包含换行符时该如何计算文本行数？

#### 背景知识

[@ohos.graphics.text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-graphics-text)是HarmonyOS提供的文本模块，该模块可提供一系列用于文本布局和字体管理的编程接口。其中[getLineCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-graphics-text#getlinecount)方法可用于返回文本的总行数。

#### 解决方案

可以使用Text组件控制器的[布局管理器对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#getlayoutmanager12)中的[getLineCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-graphics-text#getlinecount)方法获取组件内容的总行数，该方法包含了因文本过长导致的换行，能准确获取文本内容行数。

完整代码如下：

```
@Entry
@Component
struct Index1 {
  private controller: TextController = new TextController();
  textStr: string =
    '测试文本\n测试文本\n测试文本\n测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本测试文本';
  @State lineCount: number = 0;

  build() {
    Column({ space: 20 }) {
      Text(this.textStr, { controller: this.controller })
        .fontSize(20)
        .backgroundColor(Color.White)
        .borderRadius('50px')
        .padding(16)
        .margin({ left: 16, right: 16 });

      Text(`该文本总共有${this.lineCount}行`)
        .fontColor('#0A59F7');
      Button('点击计算')
        .onClick(() => {
          let layoutManager: LayoutManager = this.controller.getLayoutManager();
          let lineCount = layoutManager.getLineCount();
          this.lineCount = lineCount;
        });
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
    .backgroundColor('#efefef')
    .alignItems(HorizontalAlign.Center);

  }
}
```

效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/zSYxEad5QNGYSky75u3rNQ/zh-cn_image_0000002628561100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121429Z&HW-CC-Expire=31536000000&HW-CC-Sign=F45343114F58F6B8BAF7057A0518ED5C12F15DFC517BC3EC1323AFD4DBDA5054)
