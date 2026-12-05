---
title: "TextInput在聚焦时如何使光标回到起点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-88
fileName: faqs-arkui-88
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:18"
---
# TextInput在聚焦时如何使光标回到起点

1. TextInput组件绑定onEditChange事件，该事件可以在TextInput输入状态变化时触发。
2. 在事件回调用TextInputController.caretPosition方法设置光标位置，并需要用到setTimeout延迟方法。
  ```
  @Entry
  @Component
  struct TextInputDemo {
    controller: TextInputController = new TextInputController();
  
    build() {
      Column() {
        TextInput({ controller: this.controller })
          .onEditChange((isEditing: boolean) => {
            if (isEditing) {
              setTimeout(() => {
                // The cursor will reset to the beginning of the text after 100ms
                this.controller.caretPosition(0);
              }, 100)
            }
          })
      }
    }
  }
  ```

**参考链接**

[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)
