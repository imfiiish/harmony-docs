---
title: "How do I set the caret position to the start point for when the TextInput component obtains focus?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-88
fileName: faqs-arkui-88
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:02"
---
# How do I set the caret position to the start point for when the TextInput component obtains focus?

1. Bind the TextInput component to the onEditChange event, which is triggered when the component enters or exits the input state.
2. Call the TextInputController.caretPosition API in the event callback to set the caret position. You also need to call the setTimeout API to set the timeout.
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

**Reference**

[TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput)
