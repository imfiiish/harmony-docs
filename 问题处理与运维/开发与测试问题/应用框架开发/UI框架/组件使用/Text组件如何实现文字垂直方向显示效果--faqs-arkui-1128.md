---
title: "Text组件如何实现文字垂直方向显示效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1128
fileName: faqs-arkui-1128
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:45"
---
# Text组件如何实现文字垂直方向显示效果

#### 问题现象

页面文字需要垂直方向显示，使用Text组件怎样实现这种效果？

#### 背景知识

- Text：显示一段文本的组件。
- @BuilderParam装饰器：引用@Builder函数。

#### 解决方案

针对Text组件如何实现文字垂直方向显示，有以下解决方案：

- 方案一：可通过封装样式方法实现，使用ForEach()方法对Text组件文本内容进行遍历，再使用.split('')属性对文本内容进行分割然后各行显示。详情请参考如下示例代码：
  ```
  class Tmp {
    label: string = '';
  }
  
  
  // 封装一个方法
  @Builder
  function overBuilder(params: Tmp) {
    // 用ForEach()方法对Text组件文本内容进行遍历，再使用.split('')属性对文本内容进行分割
    ForEach(params.label.split(''), (item: string) => {
      Text(item)
        .fontSize(30);
    });
  }
  
  
  @Entry
  @Component
  struct VerticalDemo {
    @BuilderParam customOverBuilderParam: (params: Tmp) => void = overBuilder;
  
  
    build() {
      Column() {
        this.customOverBuilderParam({ label: '设置页面文字垂直方向显示' });
      }
      .height('100%')
      .width('100%')
      .alignItems(HorizontalAlign.Center);
    }
  }
  ```
- 方案二：通过设置Text组件宽度width与字号一致的方式实现，可参考如何实现文本竖向排列。效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/NYgFQO5sRt2KFERssN7Usg/zh-cn_image_0000002628569422.png?HW-CC-KV=V1&HW-CC-Date=20261205T121420Z&HW-CC-Expire=31536000000&HW-CC-Sign=715BBB53F81E97E9905AD89604EB955150DDF16A54C7429376037C2A08FA8F3E)
