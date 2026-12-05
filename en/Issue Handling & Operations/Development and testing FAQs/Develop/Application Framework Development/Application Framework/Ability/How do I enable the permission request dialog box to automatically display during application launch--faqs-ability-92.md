---
title: "How do I enable the permission request dialog box to automatically display during application launch?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-92
fileName: faqs-ability-92
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:47:01"
---
# How do I enable the permission request dialog box to automatically display during application launch?

In the **EntryAbility.ets** file, add **requestPermissionsFromUser** in the callback of **loadContent**. Refer to the code snippet below.

```
windowStage.loadContent('pages/Index', (err) => {
  let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
  atManager.requestPermissionsFromUser(this.context, ['ohos.permission.ACCESS_BLUETOOTH'])
    .then((data: PermissionRequestResult) => {
      console.info('data:' + JSON.stringify(data));
      console.info('data permissions:' + data.permissions);
      console.info('data authResults:' + data.authResults);
    }).catch((err: BusinessError) => {
    console.error('data:' + JSON.stringify(err));
  });
});
```

Declare the permission in the configuration file.

```
"requestPermissions": [
  {
    "name": "ohos.permission.ACCESS_BLUETOOTH",
    "usedScene": {
      "abilities": [
        "EntryAbility"
      ],
      "when": "inuse"
    },
    "reason": "$string:app_name"
  }
],
```

**Reference**

[abilityAccessCtrl.createAtManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#abilityaccessctrlcreateatmanager)
