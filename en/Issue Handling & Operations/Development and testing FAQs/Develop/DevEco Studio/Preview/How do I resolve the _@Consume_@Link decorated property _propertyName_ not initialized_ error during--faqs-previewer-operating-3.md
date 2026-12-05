---
title: "How do I resolve the '@Consume/@Link decorated property <propertyName> not initialized' error during preview?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-previewer-operating-3
fileName: faqs-previewer-operating-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Preview"
updated: "2026-05-15 01:46:20"
---
# How do I resolve the "@Consume/@Link decorated property <propertyName> not initialized" error during preview?

**Symptom**

During preview, a blank screen is displayed, and the error message "Preview failed. View details in the PreviewerLog window." is displayed in the upper part.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/J2MbUEOvQi27FvP4L3YrTw/en-us_image_0000002194317968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=92CE6397E867A18A81C6521B8E85516DAE29226553FD2F5767A4DC92FA2331DF)

The warning message "@Consume/@Link decorated property <propertyName> not initialized." is displayed in the PreviewerLog window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/aCM5M236QJaAL6Ryu0Ua8Q/en-us_image_0000002194158348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B1F9E7D12C7A8C9890E5FBFD003FB1EED8C5A6F8D7961F1D3E49C426E1D0B91)

**Solution**

Since members decorated with @Consume/@Link need to be bound to the parent component and cannot complete initialization when previewed in isolation, previewing pages or components that contain members decorated with @Consume (or @Link) may result in a blank screen.

Avoid directly previewing such components. Instead, preview how they look through their parent components.

The sample code is as follows:

```
// Suggest adding @ Preview on ParentComp to preview the preview effect of ChildComp
@Preview
@Component
struct ParentComp {
  // @Provide decoration is provided by the entrance component ParentComp as its descendant component
  @Provide reviewVotes: number = 10;

  build() {
    Column() {
      Button(`reviewVotes(${this.reviewVotes}), give +1`)
        .onClick(() => this.reviewVotes += 1)
      ChildComp()
    }
  }
}

// @Preview is not recommended to directly preview ChildComp
@Component
struct ChildComp {
  // The variable decorated with '@Consume' is bound to the variable decorated with '@Provide' in its ancestor component ParentComp using the same attribute name
  @Consume reviewVotes: number;
  build() {
    Column() {
      Text(`reviewVotes(${this.reviewVotes})`)
      Button(`reviewVotes(${this.reviewVotes}), give +1`)
        .onClick(() => this.reviewVotes += 1)
    }
    .width('50%')
  }
}
```
