---
title: "How do I obtain the original object before it is proxied by the ArkTS state management framework?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-367
fileName: faqs-arkui-367
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I obtain the original object before it is proxied by the ArkTS state management framework?

To obtain the original object before it is proxied by the state management framework, call the **getTarget** API.

Example:

```
import { UIUtils } from '@kit.ArkUI';

@Observed
class UserInfo {
  name: string = 'Tom';
}

@Entry
@Component
struct GetTargetDemo {
  @State info: UserInfo = new UserInfo();

  build() {
    Column() {
      Text(`info.name: ${this.info.name}`)
      Button('Change the properties of the proxy object')
        .onClick(() => {
          this.info.name = 'Alice'; // The Text component can refresh
        })
      Button('Change Original Object Property')
        .onClick(() => {
          let rawInfo: UserInfo = UIUtils.getTarget(this.info);
          if (rawInfo) {
            rawInfo.name = 'Bob'; // The Text component cannot be refreshed
          }
        })
    }
  }
}
```

**Reference**

[getTarget API: Obtaining Original Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-gettarget)
