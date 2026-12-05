---
title: "Class (Font)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-font
fileName: arkts-apis-uicontext-font
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:12"
---
# Class (Font)

**Font** manages custom font and system font information, supporting features such as registering custom fonts, obtaining the system font list, and querying detailed font information. It is applicable to scenarios where custom fonts need to be used in an application or system font resources need to be queried.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 10.
- In the following API examples, you must first use [getFont()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getfont) in **UIContext** to obtain a **Font** instance, and then call the APIs using the obtained instance.
- You are advised to use the [loadFontSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#loadfontsync) API of the font engine to register custom fonts.

#### registerFont

registerFont(options: font.FontOptions): void

Registers a custom font with the font manager.

You are advised to use the [loadFontSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#loadfontsync) API of the font engine to register the custom font.

This API is asynchronous. Font registration is an asynchronous process and does not support concurrent calls. Since registration is completed asynchronously, it is recommended to call this API in advance during the page initialization phase (such as **aboutToAppear**) to ensure that the font is registered before use.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [font.FontOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-font#fontoptions) | Yes | Custom font information to register. **NOTE** The path for the font file to register needs to be set. When reading resources within the system sandbox directory, you are advised to use a string with the **file://** path prefix. Ensure that the file exists under the sandbox directory path and has read permissions. |

**Example**

```
// xxx.ets
import { Font } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';
  private uiContext: UIContext = this.getUIContext();
  private font: Font = this.uiContext.getFont();

  aboutToAppear() {
    this.font.registerFont({
      familyName: 'medium',
      familySrc: '/font/medium.ttf' // The font folder is at the same level as the pages folder.
    });
  }

  build() {
    Column() {
      Text(this.message)
        .align(Alignment.Center)
        .fontSize(20)
        .fontFamily('medium') // medium: name of the registered custom font. You must call registerFont to register the font before using this font name.
    }.width('100%')
  }
}
```

#### getSystemFontList

getSystemFontList(): Array<string>

Obtains the list of supported fonts.

This API only takes effect on PCs/2-in-1 devices and returns an empty array on other devices.

You are advised to use the [getSystemFontFullNamesByType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#textgetsystemfontfullnamesbytype14) API to obtain the latest system-supported font list data.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| Array<string> | List of system-supported font names. The returned names can be used with the **getFontByName** method to query detailed information about the corresponding fonts. |

**Example**

```
// xxx.ets
import { Font } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  private uiContext: UIContext = this.getUIContext();
  private font: Font = this.uiContext.getFont();
  fontList: Array<string> = new Array<string>();

  build() {
    Column() {
      Button("getSystemFontList")
        .width('60%')
        .height('6%')
        .onClick(() => {
          this.fontList = this.font.getSystemFontList();
          console.info('getSystemFontList', JSON.stringify(this.fontList));
        })
    }.width('100%')
  }
}
```

#### getFontByName

getFontByName(fontName: string): font.FontInfo

Obtains information about a system font based on the font name.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fontName | string | Yes | System font name, which can be obtained through [getSystemFontList()](#getsystemfontlist). |

**Return value**

| Type | Description |
| --- | --- |
| [font.FontInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-font#fontinfo10) | Detailed information about the font. If the font cannot be found, **undefined** is returned. |

**Example**

```
// xxx.ets
import { Font, font } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  private uiContext: UIContext = this.getUIContext();
  private font: Font = this.uiContext.getFont();
  fontInfo: font.FontInfo = this.font.getFontByName('');

  build() {
    Column() {
      Button("getFontByName")
        .width('60%')
        .height('6%')
        .onClick(() => {
          this.fontInfo = this.font.getFontByName('HarmonyOS Sans Italic');
          console.info("getFontByName(): path = " + this.fontInfo.path);
          console.info("getFontByName(): postScriptName = " + this.fontInfo.postScriptName);
          console.info("getFontByName(): fullName = " + this.fontInfo.fullName);
          console.info("getFontByName(): family = " + this.fontInfo.family);
          console.info("getFontByName(): subfamily = " + this.fontInfo.subfamily);
          console.info("getFontByName(): weight = " + this.fontInfo.weight);
          console.info("getFontByName(): width = " + this.fontInfo.width);
          console.info("getFontByName(): italic = " + this.fontInfo.italic);
          console.info("getFontByName(): monoSpace = " + this.fontInfo.monoSpace);
          console.info("getFontByName(): symbolic = " + this.fontInfo.symbolic);
        })
    }.width('100%')
  }
}
```
