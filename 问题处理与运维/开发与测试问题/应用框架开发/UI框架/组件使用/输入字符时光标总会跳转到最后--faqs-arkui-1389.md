---
title: "输入字符时光标总会跳转到最后"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1389
fileName: faqs-arkui-1389
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:08"
---
# 输入字符时光标总会跳转到最后

#### 问题现象

用户将光标移动到内容中间，执行输入或删除操作后，光标总是跳到最后。

#### 背景知识

[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)：单行文本输入框组件。

[onChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput#onchange)：输入内容发生变化时，触发该回调。

[caretPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput#caretposition10)：设置光标位置。

#### 问题定位

1. 使用ArkUI Inspector查看组件实现方式，确认为TextInput组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/Zu0gHMSYTQymnSarF_Ppwg/zh-cn_image_0000002658961877.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=24D7859612C22BADF19ACCB6DF5D73B7DE6E65B24362085EF2459DBCFA92C0A0)
2. 检查TextInput的onChange事件，没有使用caretPosition设置光标位置，根据onChange函数的定义，该回调会在输入值变化后被触发，所以中间执行插入或删除操作改变value值，导致数据需要重新格式化，也就是重新赋值，此时光标会位于输入值的末尾。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/5OI_Pr9mT72LCX22VFtOrA/zh-cn_image_0000002628602666.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=49D290551A0405392D11C016A0362DB3990FAC9A7C2FE728051BF5FAD86ADA35)

#### 分析结论

onChange函数的规格，未在value值变化之前获取光标位置并重新定位。

#### 修改建议

参考以下Demo正确展示光标位置：

```
@Entry
@Component
struct TextInputExample {
  controller: TextInputController = new TextInputController();
  @State inputValue: string = '';
  @State currentCaretOffset: number = 0;

  // 自定义键盘组件
  @Builder
  CustomKeyboardBuilder() {
    Column() {
      // 数字键盘
      Grid() {
        ForEach([1, 2, 3, 4, 5, 6, 7, 8, 9, '*', 0, '#'], (item: number | string) => {
          GridItem() {
            Button(`${item}`)
              .width(110)
              .backgroundColor('#ffffff')
              .fontColor('#000000')
              .onClick(() => {
                // 在当前光标位置插入字符
                this.inputValue = this.inputValue.slice(0, this.currentCaretOffset) +
                  item + this.inputValue.slice(this.currentCaretOffset);
                this.currentCaretOffset++;
              })
          }
        })
      }
      .maxCount(3)
      .columnsGap(10)
      .rowsGap(10)
      .padding(5)
    }
    .backgroundColor(Color.Gray)
    .margin({ bottom: 36 })
    .padding({ top: 16, bottom: 16 })
  }

  build() {
    Column() {
      TextInput({ controller: this.controller, text: $$this.inputValue })
        .onChange(() => {
          this.controller.caretPosition(this.currentCaretOffset);
        })
        .onEditChange((isEditing: boolean) => {
          if (isEditing) {
            // 开始编辑时同步光标位置
            const caret = this.controller.getCaretOffset();
            this.currentCaretOffset = caret.index;
          }
        })
        .onTextSelectionChange((selectionStart) => {
          // 记录光标位置
          this.currentCaretOffset = selectionStart;
        })
        .onPaste((pasteValue: string) => {
          // 处理粘贴功能
          if (pasteValue && pasteValue.length > 0) {
            this.inputValue = this.inputValue.slice(0, this.currentCaretOffset) +
              pasteValue + this.inputValue.slice(this.currentCaretOffset);
            this.currentCaretOffset += pasteValue.length;
          }
          // 返回true表示已处理粘贴事件
          return true;
        })
        .customKeyboard(this.CustomKeyboardBuilder())
        .margin(10)
        .width('100%')
        .padding(10)
        .borderRadius(30)
    }.padding(16)
  }
}
```

效果展示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/XyBf-EyyRNqRF3lkTFVdFg/zh-cn_image_0000002658841937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=77DD30A4A2B81D9EBC9A3727B4A7E451CAABB9924745FDF43750B0B7E156AAE3)
