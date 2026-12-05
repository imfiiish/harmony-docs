---
title: "如何使两个TextInput组件有序输入内容"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1167
fileName: faqs-arkui-1167
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:50"
---
# 如何使两个TextInput组件有序输入内容

#### 问题现象

有两个TextInput组件A和B，在B组件输入的时候，需先判断A组件是否有输入内容，如果A组件没有输入内容，B组件不允许输入并提示：请先输入A组件。只有当A组件有输入内容时，B组件才可以正常输入内容并展示。请问该场景如何实现？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/DzzzjDSJTmey8vchMNudEg/zh-cn_image_0000002658809139.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE3B41E880E56D452601A16ADCDD68DC86EAF58E4A525CA8742C7ADB8448C35B)

#### 背景知识

- TextInput：单行文本输入框组件。
- @ohos.promptAction：创建并显示文本提示框、对话框和操作菜单。
- focusable：设置当前组件是否可以获焦。

#### 解决方案

1. 设置一个状态变量isShow控制B组件是否可以获取焦点。
2. 在onChange事件中使用if/else条件判断。
3. 当A组件有输入内容时，赋值isShow为true，此时B组件获取焦点能够输入。当A组件没有输入内容时，赋值isShow值为false，此时B组件获取不了焦点也不能够输入内容。

完整示例参考如下：

```
@Entry
@Component
struct OrderIndex {
  @State message: string = '';
  @State isShow: boolean = false;
  private uiContext: UIContext = this.getUIContext();

  build() {
    Column() {
      TextInput({ placeholder: 'A' })
        .margin({ top: 16, bottom: 16 })
        .onChange((val: string) => {
          this.message = val;
          if (val !== '') {
            this.isShow = true;
          } else {
            this.isShow = false;
          }
        });
      TextInput({ placeholder: 'B', })
        .focusable(this.isShow) // 是否可以获焦
        .onClick(() => {
          if (!this.isShow) {
            this.uiContext.getPromptAction().showToast({
              message: '请先输入A组件'
            });
          }
        });
    }
    .height('100%')
    .margin({ left: 16, right: 16 });
  }
}
```
