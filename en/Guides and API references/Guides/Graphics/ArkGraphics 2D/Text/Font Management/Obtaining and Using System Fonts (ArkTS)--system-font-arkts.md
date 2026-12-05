---
title: "Obtaining and Using System Fonts (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/system-font-arkts
fileName: system-font-arkts
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Text > Font Management"
updated: "2026-12-02 11:47:16"
---
# Obtaining and Using System Fonts (ArkTS)

#### Overview

System fonts are built-in fonts of the operating system. They show text when no other font is chosen, maintaining clear and uniform text presentation.

System fonts can be enabled when an application does not register custom fonts or does not explicitly specify the text style. There are multiple system fonts. You can obtain the configuration information about system fonts and switch and use system fonts based on the font family name in the information.

Currently, system fonts cannot be disabled in ArkTS, but can be disabled in native code.

#### Available APIs

The following describes the common APIs and structs related to system fonts. The external APIs in ArkTS are provided by ArkUI. For details about the APIs, see [@ohos.font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-font).

| API | Description |
| --- | --- |
| getUIFontConfig(): UIFontConfig | Obtains the system font configuration. |

#### Obtaining System Font Information

1. Import the required module.
  ```
  import { font } from '@kit.ArkUI'
  ```
2. Obtain the system font information.
  ```
  let fontConfig = font.getUIFontConfig();
  ```
3. Print the font information in logs after obtaining the system font information.
  ```
  console.info('sysFontMfg::font-dir -----------' + String(fontConfig.fontDir.length));
  for (let i = 0; i < fontConfig.fontDir.length; i++) {
    console.info(fontConfig.fontDir[i]);
  }
  console.info('sysFontMfg::generic-------------' + String(fontConfig.generic.length));
  for (let i = 0; i < fontConfig.generic.length; i++) {
    console.info('sysFontMfg::family:' + fontConfig.generic[i].family);
    for (let j = 0; j < fontConfig.generic[i].alias.length; j++) {
      console.info(fontConfig.generic[i].alias[j].name + ' ' + fontConfig.generic[i].alias[j].weight);
    }
  }
  console.info('sysFontMfg::fallback------------' + String(fontConfig.fallbackGroups.length));
  for (let i = 0; i < fontConfig.fallbackGroups.length; i++) {
    console.info('sysFontMfg::fontSetName:' + fontConfig.fallbackGroups[i].fontSetName);
    for (let j = 0; j < fontConfig.fallbackGroups[i].fallback.length; j++) {
      console.info('sysFontMfg::language:' + fontConfig.fallbackGroups[i].fallback[j].language + ' family:' +
        fontConfig.fallbackGroups[i].fallback[j].family);
    }
  }
  ```

The following figure shows some system font configuration information of the application device system. The configuration information varies according to devices.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/lAFEXkC8T8GzcCGuDVAduA/en-us_image_0000002800270104.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAD7C042EB0997AAA9C2382CF9B96DC5DDCC5CFE48A94A9370E34DBF22EEFA13)

#### Using or Switching System Fonts

There are multiple system fonts. You can obtain the configuration information about system fonts and switch and use system fonts based on the font family name (**fontFamilies** in **TextStyle**).

If no font is specified, the default system font "HarmonyOS Sans" is used to display text.

1. Import the required module.
  ```
  import { text } from '@kit.ArkGraphics2D';
  ```
2. Create **TextStyle1** and set **fontFamilies** to **HarmonyOS Sans SC**, which is the default Chinese font.
  ```
  let textStyle1: text.TextStyle = {
    color: { alpha: 255, red: 255, green: 0, blue: 0 },
    fontSize: 100,
    fontFamilies: ['HarmonyOS Sans SC']
  };
  ```
3. Create **TextStyle2** and set **fontFamilies** to **HarmonyOS Sans TC** (to compare the difference in the same text typeface).
  ```
  let textStyle2: text.TextStyle = {
    color: { alpha: 255, red: 255, green: 0, blue: 0 },
    fontSize: 100,
    fontFamilies: ['HarmonyOS Sans TC']
  };
  ```
4. Create a paragraph generator.
  ```
  // Create a paragraph style object to set the typography style.
  let myParagraphStyle: text.ParagraphStyle = {
    textStyle: textStyle1,
    align: text.TextAlign.JUSTIFY,
    wordBreak: text.WordBreak.NORMAL
  };
  // Obtain the global font set instance.
  let fontCollection = text.FontCollection.getGlobalInstance();
  // Create a paragraph generator.
  let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);
  ```
5. Add **textStyle1** and **textStyle2** to the paragraph style and add the text.
  ```
  let str: string = 'Module description\n';
  // Add the first text style and the corresponding text content.
  paragraphBuilder.pushStyle(textStyle1);
  paragraphBuilder.addText(str);
  // Add the second text style and the corresponding text content.
  paragraphBuilder.pushStyle(textStyle2);
  paragraphBuilder.addText(str);
  ```
6. Generate a paragraph for future drawing.
  ```
  let paragraph = paragraphBuilder.build();
  ```

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/SyfqGR0fQ-OG_1bcGkzeWg/en-us_image_0000002800110168.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8847F7F2B174F7F74EF3B549C1D4C727501F6042B10FDE4C0981DF33270AF1A7)
