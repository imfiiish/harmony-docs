---
title: "Why the upper extended hot zone configured with the responseRegion attribute responds to clicks but the lower one does not?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-382
fileName: faqs-arkui-382
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# Why the upper extended hot zone configured with the responseRegion attribute responds to clicks but the lower one does not?

**Possible Causes**

The **Blank** component intercepts touch events by default, causing the hot zone underneath failing to respond. The lower part of the component may contain components such as **Blank** that obscures the extended hot zone, similar to how elements with higher **zIndex** values in a **Stack** obscure those beneath them. The sample code is as follows:

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      Blank()
        .height(200)
      Text("Button 1")
        .height(60)
        .stateStyles({
          pressed: {
            backgroundColor: Color.Red
          },
          normal: {
            backgroundColor: Color.Blue
          }
        })
        .responseRegion({
          x: 0,
          y: '-50%',
          width: '100%',
          height: '200%'
        })
      Blank()
        .height(30)
    }
  }
}
```

**Solution**

Set **zIndex(1)** for **Text** to set the current layer to the top.

**Reference**

[Z-order Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-stack-layout#z-order-control)
