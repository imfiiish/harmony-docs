---
title: "Using Custom Fonts in ArkTS Widgets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-load-custom-font
fileName: arkts-ui-widget-load-custom-font
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development > ArkTS Widget UI Development"
updated: "2026-12-02 11:51:53"
---
# Using Custom Fonts in ArkTS Widgets

Starting from API version 22, the [ohos.graphics.text.FontCollection.getLocalInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#getlocalinstance22) API has been added to obtain the local font set instance. Applications can use this local instance to load custom fonts for widgets.

#### How to Develop

1. Create a widget as described in [Creating an ArkTS Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation).
2. Add the custom font file xxx.ttf to the entry\src\main\resources\rawfile directory of the project.
3. Implement the page layout code in entry/src/main/ets/widget/pages/WidgetCard.ets.
  Add two buttons to the widget page. Tapping the load font button triggers **loadFontSync** to load the font, while tapping the unload font button triggers **unloadFontSync** to unload it.

```
// entry/src/main/ets/widget/pages/WidgetCard.ets
import { text } from '@kit.ArkGraphics2D';

@Entry
@Component
struct loadFontSyncCard {
  // Use getLocalInstance to access the local font set instance.
  private fc: text.FontCollection = text.FontCollection.getLocalInstance();
  @State content: string = 'Default font';

  build() {
    Column({ space: 10 }) {
      Text(this.content)
        .fontFamily('custom') // Declare that the component uses the custom font here.
      Button('load font')
        .onClick(() => {
          // Load the custom font file.
          this.fc.loadFontSync('custom', $rawfile('xxx.ttf'));
          this.content = 'Custom font';
        })
      Button('unload font')
        .onClick(() => {
          this.fc.unloadFontSync('custom');
          this.content = 'Default font';
        })
    }.width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

- The local font set can load multiple custom fonts, with a total memory limit of 20 MB for all loaded fonts.
- All widgets in an app share a single local font set instance. After loading or unloading a custom font, the font display of all widgets is updated synchronously.

#### Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/ZFC1_naWQ2K2g_NdgyJ-_w/en-us_image_0000002800269626.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D154CE39B50E6C3734DE80D04E81BE007AF513D1C33DC32F3DF96D373200E2B)
