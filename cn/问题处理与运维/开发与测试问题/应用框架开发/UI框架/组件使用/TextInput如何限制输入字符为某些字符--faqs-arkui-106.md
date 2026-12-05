---
title: "TextInput如何限制输入字符为某些字符"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-106
fileName: faqs-arkui-106
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:20"
---
# TextInput如何限制输入字符为某些字符

TextInput的inputFilter属性可设置正则表达式，用于校验输入字符。校验不通过时，输入无效。参考代码如下：

```
@Entry
@Component
struct Index {
  controller: TextInputController = new TextInputController();

  build() {
    Column() {
      TextInput({ placeholder: 'Please input a password', text: '123456', controller: this.controller })
        .type(InputType.Password)
        .placeholderColor(Color.Gray)
        .inputFilter('[0-9]', (val) => { //Only allow the input of characters 0-9, other characters are invalid
          console.error('TextInputExample : ' + val);
          // Invalid input return 0
          return 0;
        })
    }
  }
}
```
