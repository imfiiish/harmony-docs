---
title: "Custom Font Settings"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-custom-font-settings
fileName: bpta-custom-font-settings
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > News Reading"
updated: "2026-11-23 13:52:37"
---
# Custom Font Settings

#### Overview

In application development, the font is a core visual element of the UI and a critical factor in building a positive user experience. It directly impacts the UI aesthetics, readability, and overall user experience of an application.

ArkUI provides comprehensive font control capabilities, such as custom settings for font size and weight. It supports registration of custom font files (TTF and OTF) via the [registerFont()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-font#registerfont) method, or downloading font files to the application sandbox for registration and use, enabling dynamic font switching. It also supports various text overflow strategies like ellipsis, automatic scaling, and line break control, allowing you to precisely adjust font behavior within your applications to meet diverse design needs.

This topic will introduce the implementation of the following font setting scenarios:

- Using a Custom Font to Display Text
- Reverting from a Custom Font to the System Font
- Enabling Font Size Synchronization with System Settings
- Disabling Font Size Synchronization with System Settings

#### Using a Custom Font to Display Text

**When to Use**

In the font settings page, when a user selects a font from the list, the font style across the page updates immediately. The selected font persists as the default display style even after the application is restarted.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/X4_rWNDBQUyCOU-sELnM1A/en-us_image_0000002823965693.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AEB2E6C957A952FF9246A5C94DC03E31874884A5B2277E6D8D532CD802B7052)

**How to Implement**

The **registerFont()** method registers custom fonts with the font manager, supporting both TTF and OTF file formats.

The [preferences (user preferences)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-preferences) module provides key-value data management capabilities, allowing lightweight persistent data storage, modification, and retrieval.

**How to Develop**

1. Create a utility class PreferenceUtils with the following methods:
  - getTextFontPreference(): Retrieves a preferences instance via getPreferencesSync().
  - saveModifyFont(): Writes font information to the preferences instance using putSync(), then persists the data with flush().
  - getFont(): Retrieves stored data from the preferences instance via getSync().
  ```
  export class PreferenceUtils {
    preference?: preferences.Preferences;
  
    // Get Preferences instance
    getTextFontPreference(context: Context) {
      try {
        this.preference = preferences.getPreferencesSync(context, { name: 'TextFontPreference' });
        hilog.info(0x0000, TAG, 'create preference success');
      } catch (err) {
        let error = err as BusinessError;
        hilog.error(0x0000, TAG, `create preference failed. code: ${error.code}, message:${err.message}`);
      }
    }
  
    // ...
  
    // Save Font
    saveModifyFont(textFont: string) {
      try {
        this.preference?.putSync(TEXT_FONT, textFont);
        this.preference?.flush((err: BusinessError) => {
          if (err) {
            hilog.error(0x0000, TAG, `Failed to flush. code:${err.code}, message:${err.message}`);
            return;
          }
          hilog.info(0x0000, TAG, 'Succeeded in flushing.');
        })
      } catch (err) {
        let error = err as BusinessError;
        hilog.error(0x0000, TAG,
          `putSync or flush font preference data failed. code: ${error.code}, message:${err.message}`);
      }
    }
  
    // Get Font
    getFont(): string {
      let textFont: string = '';
      try {
        textFont = this.preference?.getSync(TEXT_FONT, '') as string;
      } catch (err) {
        let error = err as BusinessError;
        hilog.error(0x0000, TAG, `getSync font preference data failed. code: ${error.code}, message:${err.message}`);
      }
      return textFont;
    }
  }
  
  export default new PreferenceUtils();
  ```
2. In the onCreate() lifecycle method of EntryAbility, call getTextFontPreference() to obtain the preferences instance.
  ```
  export default class EntryAbility extends UIAbility {
    onCreate(_want: Want, _launchParam: AbilityConstant.LaunchParam): void {
      // Get preference instance
      PreferenceUtils.getTextFontPreference(this.context);
      // ...
    }
  
    // ...
  }
  ```
3. Define a registerMyFont() method to register custom fonts.
  Specifically, obtain the **Font** object associated with the current UI context via [getFont()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getfont) of UIContext, and then call **registerFont()** on the obtained **Font** object to complete registration.
  ```
  // Register font
  export function registerMyFont(uiContext: UIContext) {
    try {
      // Register HarmonyOS Italic font through registrant Font
      uiContext.getFont().registerFont({
        familyName: $r('app.string.HarmonyOS_Italic'),
        familySrc: $rawfile('HarmonyOS_SansItalic.ttf')
      });
      // Register HarmonyOS Condensed font through registrant Font
      uiContext.getFont().registerFont({
        familyName: $r('app.string.HarmonyOS_Condensed'),
        familySrc: $rawfile('HarmonyOS_Condensed.ttf')
      });
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(0x0000, TAG, `registerFont failed. code: ${error.code}, message:${err.message}`);
    }
  }
  ```
4. Use the @StorageLink decorator to declare the fontOffset variable, which tracks the currently selected font. In the aboutToAppear() lifecycle method of the page, call registerMyFont() with the UIContext to register custom fonts, and retrieve persisted data via PreferenceUtils.getFont() and assign it to fontOffset. This ensures the previously selected font is restored after application restart.
  ```
  @StorageLink('fontOffset') fontOffset: string = '';
  // ...
  
  aboutToAppear() {
    // ...
    // Get font data from preferences
    this.fontOffset = PreferenceUtils.getFont();
    // Register font
    registerMyFont(this.getUIContext());
  }
  ```
5. In the onChange() event handler of MenuItem, update the fontOffset value and persist the selected font data via saveModifyFont().
  ```
  MenuItem({
    content: item === '' ? $r('app.string.system_default') : item,
    endIcon: this.fontOffset === item ? $r('app.media.checkmark') : ''
  })
    .onChange(() => {
      this.fontOffset = item;
      PreferenceUtils.saveModifyFont(item);
    })
  ```
6. Apply the custom font by passing the fontOffset variable to the fontFamily property.
  ```
  // Example Text Content
  Column() {
    Text($r('app.string.preview_text'))
      // ...
      .fontFamily(this.fontOffset)
  }
  .width('100%')
  .padding(12)
  .margin({ top: 35 })
  .backgroundColor('#FFF')
  .borderRadius(16)
  ```

#### Reverting from a Custom Font to the System Font

**When to Use**

When users select the system default font in the application settings, both the home page and settings page header fonts revert to the system default. This selection persists after application restart.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/xayhW1oKRZe6-EyGOyEOkQ/en-us_image_0000002824005681.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=49770527FC4E53510A22D140B3805D7489D78DF1B865A78D5653C059C3A18857)

**How to Implement**

The system default font is the sans-serif HarmonyOS Sans. Explicitly setting the **fontFamily** property to an empty string produces the same effect as not setting the property at all, causing the text to fall back to the default system font while preserving other properties like font style and weight.

**How to Develop**

1. For details about the method definition, see Using a Custom Font to Display Text.
2. In the onChange() event handler of MenuItem, modify the fontOffset value and update the preferences configuration via saveModifyFont().
  ```
  Menu() {
    ForEach(this.menuItemArr, (item: string) => {
      MenuItem({
        content: item === '' ? $r('app.string.system_default') : item,
        endIcon: this.fontOffset === item ? $r('app.media.checkmark') : ''
      })
        .onChange(() => {
          this.fontOffset = item;
          PreferenceUtils.saveModifyFont(item);
        })
    }, (item: string) => item)
  }
  // ...
  ```
3. Apply the font change by passing the fontOffset variable to the fontFamily property.
  ```
  Text($r('app.string.preview_text'))
    // ...
    .fontFamily(this.fontOffset)
  ```

#### Enabling Font Size Synchronization with System Settings

**When to Use**

On the settings page, when the user toggles the switch ON, the application font size will dynamically adjust according to system settings. In this state, the **Slider** component that customizes the font size and font weight will be disabled and become non-interactive.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/B0qsuI-9R5mdF0zQfJ90qw/en-us_image_0000002795565648.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=575425590F586C826D9FFB42B2BD87CF98ABCD793E8554F3F971EFED51499171)

**How to Implement**

In the application configuration file [app.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file), the **configuration** field specifies whether the application font size follows system changes. When the **fontSizeScale** property under the **configuration** field is set to **followSystem** and the **fontSize** property uses fp (logical pixels) as the unit, the application font size will scale accordingly when the font size scaling ratio in the system settings is modified.

**How to Develop**

1. Define a configuration file *xxx*.json under AppScope/resources/base/profile with the following properties:
  Values of **fontSizeScale** (default: **nonFollowSystem**):
  - followSystem: Follow the system settings.
  - nonFollowSystem: Do not follow the system settings.
  fontSizeMaxScale
  : Sets the maximum scaling ratio of application font size relative to system font size when
  fontSizeScale
  is set to
  followSystem
  .
  ```
  {
    "configuration": {
      "fontSizeScale": "followSystem",
      "fontSizeMaxScale": "2"
    }
  }
  ```
2. In the app.json5 configuration file, use the configuration field to specify whether the application font size follows system settings.
  ```
  {
    "app": {
      "bundleName": "com.example.textdisplayfont",
      "vendor": "example",
      "versionCode": 1000000,
      "versionName": "1.0.0",
      "icon": "$media:layered_image",
      "label": "$string:app_name",
      "configuration": "$profile:configuration"
    }
  }
  ```
3. After configuration, the application font size and weight will automatically adjust according to system settings.
4. In the onChange() method of the Toggle component, modify the toggleState variable.
  ```
  Toggle({ type: ToggleType.Switch, isOn: this.toggleState })
    .onChange((isOn: boolean) => {
      this.toggleState = isOn;
    })
  ```
5. Control the interactivity of the Slider component based on toggleState:
  When **toggleState** is **true** (follow the system settings), **Slider** is disabled and non-interactive; when **toggleState** is **false** (do not follow the system settings), **Slider** is enabled and interactive.
  ```
  Slider({
    min: -4,
    max: 4,
    value: this.fontSizeOffset,
    style: SliderStyle.InSet
  })
    .width('90%')
    .margin({ top: 12 })
    .enabled(!this.toggleState)
  ```

#### Disabling Font Size Synchronization with System Settings

**When to Use**

When the user toggles the switch OFF on the settings page, the **Slider** component becomes available for adjusting page font size. Font size changes in system settings will not affect the application.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/o7hUxf0ZTXuY8dY2QN4N6Q/en-us_image_0000002795405706.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAA55664972AB23CEE46A17E01C53453A21DE709B9F33760692232D6EF407E37)

**How to Implement**

When the **fontSize** property uses physical pixels (px) as the unit in the [app.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file) configuration file, the page font size becomes independent of system settings, regardless of the **configuration** settings.

**How to Develop**

1. Use the getDefaultDisplaySync() method to retrieve the display screen instance, and then obtain the device's physical pixel density densityDPI from the display object. Pass logical pixel (fp) values to the fp2pxUtil() method for conversion to physical pixel (px) values.
  ```
  // Convert fp to px
  export function fp2pxUtil(fp: number): string {
    const pxStr: string = 'px';
    let pxVal: number = 0;
    let displayClass: display.Display | null = null;
    try {
      displayClass = display.getDefaultDisplaySync();
      pxVal = fp * (displayClass.densityDPI / 160);
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(0x0000, TAG, `get densityDPI failed. code: ${error.code}, message:${err.message}`);
    }
    return pxVal + pxStr;
  }
  ```
2. Implement font unit switching logic based on the toggleState variable to control whether the page font follows system settings:
  - When toggleState is true, use number-type values with fp as the unit (font following the system settings).
  - When toggleState is false, call the fp2pxUtil() method to convert the passed values to px units (font independent of the system settings).
  ```
  Text($r('app.string.setting'))
    .width('100%')
    .fontWeight(700)
    .fontSize(this.toggleState ? 26 : fp2pxUtil(26))
  ```

#### FAQs

#### How to Obtain System Scaling Factors to Modify Application Font Size?

1. To prevent the application's font size from changing with system settings, you can either omit the configuration tag in app.json5, or set the fontSizeScale attribute to nonFollowSystem in the file specified by the configuration tag.
2. Obtain changes to system settings such as the font size scaling factor (fontSizeScale) and font weight scaling factor (fontWeightScale) via onConfigurationUpdated(), and listen for system environment changes via ApplicationContext.on('environment'). The sample code is as follows:
  ```
  // System environment change information
  let envCallback: EnvironmentCallback = {
    onConfigurationUpdated(config) {
      envFont.fontSizeScale = config.fontSizeScale; // Font size scaling ratio
      envFont.fontWeightScale = config.fontWeightScale; // Font thickness scaling ratio
    },
    onMemoryLevel(level) {
      hilog.info(DOMAIN, TAG, `onMemoryLevel level: ${level}`);
    }
  }
  let appContext = this.context.getApplicationContext();
  // Register to monitor changes in the system environment
  callbackId = appContext.on('environment', envCallback);
  ```
3. At the position where font size adjustment is required, set the fontSize() attribute by multiplying the base font size by the font scaling factor.

#### Sample Code

- Implementing Font Settings
