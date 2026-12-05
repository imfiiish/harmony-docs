---
title: "文本超出显示的高度范围"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-867
fileName: faqs-arkui-867
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:35"
---
# 文本超出显示的高度范围

#### 问题现象

文本超出了当前显示的高度范围，与背景框冲突。

#### 背景知识

- Text：显示一段文本的组件，默认自动折行。
- textOverflow：设置文本超长时的显示方式。
- maxLines：设置文本的最大行数。默认情况下，文本是自动折行的，如果指定此属性，则文本最多不会超过指定的行。如果有多余的文本，可以通过textOverflow来指定截断方式。
- bindContextMenu：给组件绑定菜单，控制菜单显隐的触发方式为长按或右键点击，弹出的菜单项需自定义。

#### 问题定位

1. 通过DevEco Testing For Device的UIViewer工具可以看到Text组件的宽为1197，高为130。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/xCFXgrG-QNCgdOk8UxJ7qQ/zh-cn_image_0000002628558798.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=A44AED051FF29B0C59B46228C6C695A401C4E08A5503B54DB24C9879BB7AF477)
2. 父组件Column的宽为1216，高为260。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/c6myHv7_TduQriiJ4OAdPA/zh-cn_image_0000002658918115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD387EF78DD099F8ABE848A1181D3CEB0C7A80F872C3F44286B9CC159A85E672)
3. Text文本组件和其父组件宽高属性正常，但文本显示高度明显超过了Text和其父组件的高度范围。

#### 分析结论

[Text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text)文本组件是默认自动折行，当文本内容过多时，会超过组件的显示区域。

#### 修改建议

- 方案一：使用滚动组件嵌套Text组件，当Text的文本内容超出范围时，可以通过滚动显示。
  ```
  @Entry
  @Component
  struct LongTextSolution1 {
    textContent: string =
      "这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。" +
        "这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。";
  
    build() {
      Column() {
        Scroll() {
          Column() {
            Text(this.textContent)
              .fontSize(16);
          }
          .width('100%');
        }
        .width('90%')
        .height(100)
        .padding(10)
        .borderRadius(12)
        .scrollBar(BarState.Off)
        .backgroundColor('#f1f3f5');
      }
      .width('100%')
      .alignItems(HorizontalAlign.Center)
      .margin({ top: 16 });
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/tFAP-GPsSPGq9nQfnuOKJg/zh-cn_image_0000002628398898.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=52998B5E474B12BF2E2A6BA5ECC869E038D613687A0C24C7AF4234DBC5561F9C)
- 方案二：配置Text组件的maxLines和textOverflow属性，使得文本最大显示行数在组件高度范围内，并且超出部分通过省略号显示。长按文本通过bindContextMenu绑定菜单显示完整内容。
  ```
  @Entry
  @Component
  struct LongTextSolution2 {
    textContent: string =
      "这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。" +
        "这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。";
  
    build() {
      Column() {
        Column() {
          Text(this.textContent)
            .fontSize(16)
            .maxLines(4)
            .width('100%')
            .textOverflow({ overflow: TextOverflow.Ellipsis })
            .bindContextMenu(this.buildContextMenu, ResponseType.LongPress, { backgroundColor: Color.White });
        }
        .width('90%')
        .height(100)
        .padding(10)
        .borderRadius(12)
        .backgroundColor('#f1f3f5');
      }
      .width('100%')
      .alignItems(HorizontalAlign.Center)
      .margin({ top: 16 });
    }
  
    @Builder
    buildContextMenu() {
      Text(this.textContent)
        .fontSize(16)
        .margin(24);
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/avGlTapAR0uUjV3YRh2tIg/zh-cn_image_0000002658798175.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=64649685863DDE4F7DBE78D459338B6137583929A079071BA473EC7ADA506018)
- 方案三：Text父组件高度设置为auto或自定义高度。
  ```
  @Entry
  @Component
  struct LongTextSolution3 {
    textContent: string =
      "这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。" +
        "这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。这是一段测试文本。";
  
    build() {
      Column() {
        Column() {
          Text(this.textContent)
            .fontSize(16)
            .height('auto');
  
        }
        .width('90%')
        .height('auto')
        .padding(10)
        .borderRadius(12)
        .backgroundColor('#f1f3f5');
      }
      .width('100%')
      .alignItems(HorizontalAlign.Center)
      .margin({ top: 16 });
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/fgcwYDMlTpm80ZOFX8fNTQ/zh-cn_image_0000002628558802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=1230C9484AE049A6255016832AC9F5A0331F79162D2DDA590374DEAE071C2FB1)
