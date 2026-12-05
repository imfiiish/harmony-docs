---
title: "What are typical scenarios and usage of this in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-55
fileName: faqs-arkts-55
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:55"
---
# What are typical scenarios and usage of this in ArkTS?

In ArkTS, to access object properties and methods in a class, you can use **this** or call **UIContext.getHostContext** in the callback of a custom component.

- For a class, this points to the object created from the class instantiation.
  ```
  class UserInfo {
    name: string = 'xxx';
  
    getName() {
      return this.name;
    }
  }
  
  const user: UserInfo = new UserInfo();
  ```
- For a custom component, this is used in a callback event and points to the custom component itself. Therefore, UIContext.getHostContext(this) is used.
