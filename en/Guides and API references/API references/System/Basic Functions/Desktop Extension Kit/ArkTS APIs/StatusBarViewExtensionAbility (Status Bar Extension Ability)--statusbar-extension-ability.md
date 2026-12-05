---
title: "StatusBarViewExtensionAbility (Status Bar Extension Ability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/statusbar-extension-ability
fileName: statusbar-extension-ability
lang: en
section: "Guides and API references > API references > System > Basic Functions > Desktop Extension Kit > ArkTS APIs"
updated: "2026-12-02 12:01:07"
---
# StatusBarViewExtensionAbility (Status Bar Extension Ability)

StatusBarViewExtensionAbility is a status bar extension ability inherited from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#uiextensionability). It is used to provide apps with the capability of accessing the pop-up window displayed when users left-click an app icon in the status bar.

The APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

#### Modules to Import

```
import { StatusBarViewExtensionAbility } from '@kit.DeskTopExtensionKit';
```

**Example:**

```
import { StatusBarViewExtensionAbility } from '@kit.DeskTopExtensionKit';
import { UIExtensionContentSession, Want } from '@kit.AbilityKit';

let TAG = "MyStatusBarViewAbility";

export default class MyStatusBarViewAbility extends StatusBarViewExtensionAbility {
  // Called when a StatusBarViewExtensionAbility instance is created.
  onCreate() {
    console.info(TAG, `onCreate`);
  }

  // Called when a UIExtensionContentSession instance is created.
  onSessionCreate(want: Want, session: UIExtensionContentSession) {
    console.info(TAG, `onSessionCreate, want: ${JSON.stringify(want)}`);
    session.loadContent('pages/StatusBarPage');
  }

  // Called when a StatusBarViewExtensionAbility component is initially launched into the foreground or transitions from the background to the foreground.
  onForeground() {
    console.info(TAG, `onForeground`);
  }

  // Called when a StatusBarViewExtensionAbility component transitions from the foreground to the background.
  onBackground() {
    console.info(TAG, `onBackground`);
  }

  // Called when a UIExtensionContentSession instance is destroyed.
  onSessionDestroy(session: UIExtensionContentSession) {
    console.info(TAG, `onSessionDestroy`);
  }

  // Called when a StatusBarViewExtensionAbility component is destroyed.
  onDestroy() {
    console.info(TAG, `onDestroy`);
  }
}
```
