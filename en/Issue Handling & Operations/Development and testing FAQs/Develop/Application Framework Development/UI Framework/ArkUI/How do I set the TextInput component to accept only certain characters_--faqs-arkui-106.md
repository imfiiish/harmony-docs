---
title: "How do I set the TextInput component to accept only certain characters?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-106
fileName: faqs-arkui-106
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:03"
---
# How do I set the TextInput component to accept only certain characters?

Set the **inputFilter** attribute of the **TextInput** component to a regular expression to validate the characters being entered. If the validation fails, the input will be considered invalid. The code snippet is as follows:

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
