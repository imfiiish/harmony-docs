---
title: "Using Smart Text Data Detector"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-data-detector
fileName: web-data-detector
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Processing Web Page Content"
updated: "2026-12-02 11:50:05"
---
# Using Smart Text Data Detector

Since API version 20, ArkWeb provides the text segmentation and recognition feature on HTML5 pages, enabling segmented-text highlighting, long-press preview, and text-selection menus extension. To use this feature, set [enableDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#enabledatadetector20) to **true**. The default value is **false**.

This feature is mainly used to automatically identify entities such as phone numbers and URLs on HTML5 pages and provide convenient interaction operations. For example, a user can click a phone number to make a call or click a URL to view the address on the map, improving user experience.

The recognizable entity types include phone numbers, URLs, email addresses, addresses, and time. For details, see [TextDataDetectorType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textdatadetectortype11).

#### Segmented Text Highlighting

After the HTML5 page in the **Web** component is loaded, the special entities on the page are automatically identified and highlighted. Entities that appear after the page changes are not highlighted.

The filtering rules for highlighting special entities are as follows:

- Text entities in the text box and editable area are not processed.
- Text entities in the <a></a> tag are not processed.
- Text entities in cross-domain iframes and nested iframes are not processed.
- Text entities that cross nodes are not highlighted, for example, <p>Sa<span>turday</span></p>.

After being highlighted, text entities on the page are converted into hyperlinks. When they are touched or left-clicked, the operation menu is displayed based on the entity type.

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct Index {
  webController: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Row() {
        Button('Refresh')
          .onClick(() => {
            this.webController.refresh();
          })
      }

      Web({
        src: $rawfile('index.html'),
        controller: this.webController
      })
        .enableDataDetector(true)
        .dataDetectorConfig({
          types: []  // Entity recognition type. If this parameter is left empty, all types are recognized.
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

HTML file to be loaded:

```
<!-- index.html -->
<!DOCTYPE html>
<html>
<head>
    <title>Test</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body>
    <p>Telephone: 400-123-4567</p>
    <p>Email address: test@example.com</p>
    <p>URL: https://www.example.com/</p>
    <p>Date: 2025.06.01</p>
    <p>Address: Zhongguancun, Haidian District, Beijing</p>
    <p>Sa<span>turday</span> will not be highlighted and Saturday will be highlighted</p>
</body>
</html>
```

Click a text entity to display the corresponding operation menu, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/LLDwjKKHTCqOkpKWTsb3aA/en-us_image_0000002828669453.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D0D7D7E99D29655BBD212D5F4B19BD5CC54416601712B5D06CB4F8688116B7A)

Right-clicking or dragging the mouse triggers the default behavior of the hyperlink.

When the [dataDetectorConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#datadetectorconfig20) API is not used or **enablePreviewMenu** of the [TextDataDetectorConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textdatadetectorconfig11) attribute is set to **false**, long-pressing or dragging triggers the default behavior of the hyperlink, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/KkCDQ8pDQya9u9fjeRzKFw/en-us_image_0000002800269570.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BF094D11B5C4F9ACA93F516EF65AA29FF94288CC704FC6320559612E6F41BA2)

If the computed style of the text element on the page contains **user-select:none**, the **Select text** option in the entity menu is invalid. However, the entity text can still be copied when [copyOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#copyoptions11) is not **CopyOptions.None**.

#### Long Press Preview

To use the long-press preview functionality, you need to configure [dataDetectorConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#datadetectorconfig20) as follows:

```
Web({
src: $rawfile('index.html'),
controller: this.webController
})
.enableDataDetector(true)
.dataDetectorConfig({
  enablePreviewMenu: true,  // Enable the long-press preview functionality.
  types: []
})
```

If [copyOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#copyoptions11) is not set to **CopyOptions.None**, a preview menu is displayed when you long-press the highlighted entity text, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/eMKf6gGMSZ6LE94PRtP5vQ/en-us_image_0000002800109634.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9101D3726E239B3991071B38C33373C5099187099B9AC8AC42AD3D2EB788426)

The [custom menu](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-menu#custom-menu) bound through [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#bindselectionmenu13) does not affect the data detection long-press preview menu. Long-pressing a highlighted data detection hyperlink does not bring up the custom hyperlink menu, and long-pressing a regular hyperlink does not bring up the data detection preview menu either.

#### Text Selection Menu Extension

Since API version 22, the [enableSelectedDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#enableselecteddatadetector22) can be used to configure whether to enable the AI option in the text selection menu.

In a non-editing area, when the selected text meets the following conditions, the text selection menu displays the corresponding AI menu item:

- The UTF-8-encoded selected text does not exceed 255 bytes.
- The selected text contains only one entity that matches a detection type (the supported detection types can be configured through dataDetectorConfig).
- The text is not in the Select all operation state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/Jglk3mC8RuC_06D0tJmZaA/en-us_image_0000002828549527.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=78C3394C1F78CDEA627663D1006E8285391C73B76A9A775663D29D2771CDBA03)

The AI menu item is displayed as long as the preceding conditions are met, regardless of whether the highlighted entity text is selected.
