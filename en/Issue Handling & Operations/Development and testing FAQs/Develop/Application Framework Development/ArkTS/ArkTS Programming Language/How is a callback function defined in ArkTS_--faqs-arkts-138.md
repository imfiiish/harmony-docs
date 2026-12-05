---
title: "How is a callback function defined in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-138
fileName: faqs-arkts-138
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# How is a callback function defined in ArkTS?

The following is an example:

1. Define the callback function.
  ```
  // Define 2 parameters on the page, return empty callback function
  myCallback: (a: number,b: string) => void = () => {}
  ```
2. Initialize the callback function by assigning values.
  ```
  aboutToAppear() {
    // Initialization of callback function
    this.myCallback = (a,b) => {
      console.info(`handle myCallback a=${a},b=${b}`)
    }
  }
  ```
