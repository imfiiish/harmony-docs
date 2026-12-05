---
title: "如何在App启动时让各种权限弹窗的申请自动弹出"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-92
fileName: faqs-ability-92
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:33"
---
# 如何在App启动时让各种权限弹窗的申请自动弹出

将requestPermissionsFromUser接口放到EntryAbility.ets文件的loadContent回调中，参考代码如下：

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

在设置文件中声明目标权限：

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

**参考链接**

[abilityAccessCtrl.createAtManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-abilityaccessctrl#abilityaccessctrlcreateatmanager)
