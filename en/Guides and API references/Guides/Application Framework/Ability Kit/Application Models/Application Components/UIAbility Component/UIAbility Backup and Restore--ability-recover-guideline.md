---
title: "UIAbility Backup and Restore"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-recover-guideline
fileName: ability-recover-guideline
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components > UIAbility Component"
updated: "2026-12-02 11:52:04"
---
# UIAbility Backup and Restore

#### When to Use

When an application runs in the background, it may be closed or its process may exit due to reasons such as system resource management. Direct application exit may cause user data loss. If the application has enabled the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) backup and restore feature in [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) and saved temporary data, the previous state and data (including the application page stack and the data saved in the [onSaveState()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onsavestate) API) can be restored the next time the application is started after exit, thereby ensuring a consistent user experience.

If the application is stopped normally, the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) backup process is not triggered. If the application is started normally (for example, by calling the **startAbility** API or clicking the icon), the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) restore process is not triggered.

#### Working Mechanism

- UIAbility data backup: When an application runs in the background and exits abnormally due to system resource management, process kill, unexpected crash, or other reasons, the system automatically calls onSaveState() to perform backup.
- UIAbility data restore: The restored Want data can be obtained in the onCreate() lifecycle of the application, and the page stack data is restored in the onWindowStageCreate() lifecycle of the application.

#### Constraints

- The [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) backup and restore feature supports multiple instances. Backup data is stored in the application sandbox path as files for seven days.
- Backup data is stored in the parameters field of [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want#want). Due to serialization size limits, the maximum supported data size is 200 KB.
- Data restore is unavailable after device restart.
- The backup and restore mechanism depends on the mission retention mechanism. If the application sets [removeMissionAfterTerminate](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) to true, or the device does not support mission retention (for example, PC/2-in-1 devices), the backup and restore mechanism does not take effect.
- The data backup and restore feature is unavailable for a [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

#### Available APIs

The [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) backup and restore API is provided by the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) module. You can directly use **this.context** in the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) to call them. For details, see [How to Develop](#how-to-develop).

| API | Description |
| --- | --- |
| setRestoreEnabled(enabled: boolean): void | Sets whether to enable backup and restore for the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability). |

The [setRestoreEnabled()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#setrestoreenabled14) API must be called during application initialization (before [onForeground()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onforeground)), for example, in the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) call of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability).

#### How to Develop

To enable [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) backup and restore during application module initialization, refer to the code snippet below.

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
// ···

const DOMAIN = 0x0000;

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    hilog.info(DOMAIN, 'EntryAbility', '[Demo] EntryAbility onCreate');
    this.context.setRestoreEnabled(true);
    // ···
  }

// ···
}
```

To proactively save data and restore the data when the UIAbility is started, refer to the code snippet below.

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
// ···

const DOMAIN = 0x0000;

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    hilog.info(DOMAIN, 'EntryAbility', '[Demo] EntryAbility onCreate');
    this.context.setRestoreEnabled(true);
    if (want && want.parameters) {
      let recoveryMyData = want.parameters['myData'];
    }
  }

  onSaveState(reason: AbilityConstant.StateType, wantParam: Record<string, Object>): AbilityConstant.OnSaveResult {
    // Save the application data.
    hilog.info(DOMAIN, 'EntryAbility', '[Demo] EntryAbility onSaveState');
    wantParam['myData'] = 'my1234567';
    return AbilityConstant.OnSaveResult.ALL_AGREE;
  }

// ···
}
```
