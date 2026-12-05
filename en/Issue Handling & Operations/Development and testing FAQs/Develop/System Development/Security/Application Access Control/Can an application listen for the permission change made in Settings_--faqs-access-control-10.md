---
title: "Can an application listen for the permission change made in Settings?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-access-control-10
fileName: faqs-access-control-10
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Application Access Control"
updated: "2026-05-15 01:46:50"
---
# Can an application listen for the permission change made in Settings?

[on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#on18) can be used to listen for the permission change of an application. The following sample code listens for the permission change of **ohos.permission.APPROXIMATELY_LOCATION**. You need to declare the permission in **module.json5**. The sample code is as follows:

```
import { abilityAccessCtrl, Permissions } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  aboutToAppear(): void {
    let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
    let permissionList: Array<Permissions> = ['ohos.permission.APPROXIMATELY_LOCATION'];
    try {
      atManager.on('selfPermissionStateChange', permissionList, (data: abilityAccessCtrl.PermissionStateChangeInfo) => {
        console.info('receive permission state change, data:' + JSON.stringify(data));
      });
    } catch (err) {
      console.error(`catch err->${JSON.stringify(err)}`);
    }
  }

  build() {
    // ...
  }
}
```
