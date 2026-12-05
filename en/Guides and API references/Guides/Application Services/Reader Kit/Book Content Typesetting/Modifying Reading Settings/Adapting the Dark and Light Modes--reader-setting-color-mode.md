---
title: "Adapting the Dark and Light Modes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-setting-color-mode
fileName: reader-setting-color-mode
lang: en
section: "Guides and API references > Guides > Application Services > Reader Kit > Book Content Typesetting > Modifying Reading Settings"
updated: "2026-12-02 11:49:37"
---
# Adapting the Dark and Light Modes

When your app needs to dynamically switch themes based on device dark/light mode changes, you can use the **onConfigurationUpdate** callback of **UIAbility** to detect mode changes and then set font and background colors accordingly.

#### API Description

This function involves one API. See the following table for detailed API information.

| API | Description |
| --- | --- |
| [setPageConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#setpageconfig)(pageConfig: ReaderSetting): void | Sets or modifies page typesetting attributes. |

#### Preparations

Before adapting the dark and light modes, ensure that you have [built a reader](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-read-page).

#### Development Procedure

1. Listen to the **onConfigurationUpdate** callback of **UIAbility**, and save the value of **colorMode** to [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage) that manages the app-level variable status.
  ```
  import { Configuration, UIAbility } from '@kit.AbilityKit';
  
  export default class EntryAbility extends UIAbility {
  
    onConfigurationUpdate(newConfig: Configuration): void {
      AppStorage.setOrCreate('colorMode', newConfig.colorMode);
    }
  }
  ```
2. Use the [@StorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storagelink) decorator to listen to the **colorMode** value changes. If the value changes, trigger the change of the theme color accordingly.
  ```
  import { ConfigurationConstant } from '@kit.AbilityKit';
  
  @StorageLink('colorMode') @Watch('colorModeChange') colorMode: ConfigurationConstant.ColorMode =
    ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET;
  
  /**
   * Change the theme accordingly when the system dark mode changes.
   */
  colorModeChange() {
    if (this.colorMode === ConfigurationConstant.ColorMode.COLOR_MODE_DARK) {
      this.readerSetting.nightMode = true;
      this.readerSetting.fontColor = '#ffffff';
      this.readerSetting.themeColor = '#202224';
    } else {
      this.readerSetting.nightMode = false;
      this.readerSetting.fontColor = '#000000';
      this.readerSetting.themeColor = '#FFFFFF';
    }
    this.readerComponentController.setPageConfig(this.readerSetting);
  }
  ```
