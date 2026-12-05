---
title: "What should I do if the width setting of the button component does not match its actual width?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-button-width-problem
fileName: faqs-button-width-problem
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > Other"
updated: "2026-11-19 02:50:15"
---
# What should I do if the width setting of the button component does not match its actual width?

The maximum width of the **button** component is 448 px by default. To make it wider than 448 px, you can set **max-width** to **none** or a sufficiently large value to override the default style.

**Example:**

```
<!-- hxml -->
<button class="myButton">Button</button>
```

```
/* CSS style */
.myButton {
  width: 100%;
  max-width: none; /* Remove the maximum width limit. */
}
```
