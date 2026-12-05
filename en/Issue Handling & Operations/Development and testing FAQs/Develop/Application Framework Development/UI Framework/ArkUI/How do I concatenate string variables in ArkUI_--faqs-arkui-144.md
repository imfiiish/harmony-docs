---
title: "How do I concatenate string variables in ArkUI?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-144
fileName: faqs-arkui-144
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I concatenate string variables in ArkUI?

**Question**

How can string variable concatenation be implemented in ArkUI components, especially for enabling the string content to automatically adapt to language changes? How do I concatenate the following string variables of the **Text** component?

```
Text($r('app.string.EntryAbility_desc', 'Hello'))
```

**Answer**

You can use **%d** and **%s** in the resource file for concatenation. The following is an example.

1. Modify the src/main/resources/zh_CN/element/string.json file and add %d to the content to be concatenated.
  ```
  {
    "string": [
      {
        "name": "module_desc",
        "value": "Module description%d"
      },
      {
        "name": "EntryAbility_desc",
        "value": "description"
      },
      {
        "name": "EntryAbility_label",
        "value": "label"
      }
    ]
  }
  ```
  Modify the **src/main/resources/en_US/element/string.json** file and add **%d** to the content to be concatenated.
  ```
  {
    "string": [
      {
        "name": "module_desc",
        "value": "module description%d"
      },
      {
        "name": "EntryAbility_desc",
        "value": "description%d"
      },
      {
        "name": "EntryAbility_label",
        "value": "label"
      }
    ]
  }
  ```
2. Use $r(*xx*) and the variable in the page component.
  ```
  @Entry
  @Component
  struct Page1 {
    @State num1: number = 100;
  
    build() {
      Row() {
        Column() {
          Text($r('app.string.module_desc', this.num1))
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
3. When the user switches between languages, the corresponding variable information is automatically displayed.

**Reference**

[Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access)
